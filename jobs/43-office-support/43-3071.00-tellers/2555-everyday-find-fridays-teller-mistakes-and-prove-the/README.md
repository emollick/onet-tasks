# Find Friday's teller mistakes and prove the branch

[All jobs](../../../README.md) › [Office support](../../README.md) › [Tellers](../README.md) › everyday assignment for O\*NET task 2555

> **O\*NET task:** Identify transaction mistakes when debits and credits do not balance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Trace why a savings and loan branch's teller drawers and scanned items did not balance one Friday, then complete the daily proof form with each mistake and its correction. |
|:---|:---|
| Employer (invented) | Knowlton Savings & Loan Company, College Hill branch, Cincinnati, OH |
| To hand over | Excel workbook (completed branch daily proof, difference log and corrections) |
| Time a person needs from scratch | **4.5 hours** (three estimates: 4.5, 4.5, 5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jennifer Weber  
> **To:** Jin Lucas  
> **Date:** Monday, July 13, 2026, 9:24 AM  
> **Subject:** Fwd: Br 04 out of proof, Fri 7/10
>
> Morning Jin,
>
> Well, Friday was a day. See Monique's note below. All three drawers are out too (vault's fine), so it's a bit of everything. Could you run it down and get the branch back in proof?
>
> I need the T-20 filled in for Friday, all three tabs: the proof, the difference log with each mistake on its own line, and the corrections. Blank form's attached. Send it back as one Excel file. Helen signs the tickets and then the whole thing goes to Monique, so write the descriptions so she can work from them without calling us.
>
> Christina and I recounted the pieces in every drawer and the vault before we opened and they match the sheets, so no need to wonder about that. If a few bucks are left at the end that nothing explains, run it to over/short like always.
>
> Attached: teller journal, capture listing, copies of all the tickets and checks, the cash sheets, the blank T-20, and BP-14 in case you want the account numbers.
>
> By 3 today would be great. Thanks a million.
>
> Jennifer
>
> ---------- Forwarded message ----------  
> **From:** Monique Oliver, Deposit Operations <moliver@knowltonsavings.com>  
> **To:** Jennifer Weber <jweber@knowltonsavings.com>  
> **Date:** Monday, July 13, 2026, 8:47 AM  
> **Subject:** Br 04 out of proof, Fri 7/10
>
> Hi Jennifer,
>
> College Hill's Friday work didn't prove. Debits 76,991.27, credits 77,001.62, so credits are over by 10.35. Don't let the small number fool you, the batches are worse:
>
> - 04-41: debits over 316.00
> - 04-42: credits over 25.00
> - 04-43: credits over 301.35
>
> I'm holding all three. Please send the completed T-20 with your correction tickets and any capture adjustments this afternoon.
>
> Thanks,  
> Monique

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BP-14\_branch\_daily\_proof.docx](inputs/BP-14_branch_daily_proof.docx) · Word document, 38 KB
- [BR04\_cash\_sheets\_20260710.pdf](inputs/BR04_cash_sheets_20260710.pdf) · PDF, 24 KB
- [BR04\_item\_capture\_20260710.csv](inputs/BR04_item_capture_20260710.csv) · CSV table, 16 KB
- [BR04\_teller\_journal\_20260710.csv](inputs/BR04_teller_journal_20260710.csv) · CSV table, 13 KB
- [BR04\_tickets\_and\_checks\_20260710.pdf](inputs/BR04_tickets_and_checks_20260710.pdf) · PDF, 122 KB
- [T-20\_branch\_daily\_proof\_BLANK.xlsx](inputs/T-20_branch_daily_proof_BLANK.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [T-20\_Br04\_2026-07-10.xlsx](output/T-20_Br04_2026-07-10.xlsx) · Excel workbook, 15 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Jennifer,
>
> The T-20 for Friday is done, all three tabs. With the corrections in it, the branch proves: all three batches go to zero at 76,704.77 each side. The only cash left over is 5.00 short in drawer 43, which I ran to over/short.
>
> **What was wrong**
>
> | Drawer | Mistake | Amount | Fix |
> |---|---|---|---|
> | 41 | Deposit (seq 41016): cash keyed 860.00, slip says 680.00 | 180.00 | Ticket 01 |
> | 41 | Deposit (seq 41034): 100.00 cash back not keyed | 100.00 | Ticket 02 |
> | 41 | Check 4426 captured as 1,284.36, should be 1,248.36 | 36.00 | Capture change |
> | 42 | Vault transfer (seq 42021) keyed 250.00, ticket says 2,500.00 | 2,250.00 | Ticket 03 |
> | 42 | 150.00 savings withdrawal (seq 42029) keyed as a deposit | 300.00 | Ticket 04 |
> | 42 | Cashed check 3119 (seq 42014) never scanned | 325.00 | Capture add |
> | 43 | Check deposit (seq 43024) keyed as cash | 245.50 | Ticket 05 |
> | 43 | Deposit slip (seq 43009) scanned twice | 546.85 | Capture delete |
> | 43 | 6 rolls of nickels written as 30.00, should be 12.00 | 18.00 | Fixed on the proof |
> | 43 | Short, not located | 5.00 | Ticket 06, to 5910 |
>
> **Before it goes to Monique**
> - **Helen's approval:** she needs to approve all six ledger tickets and sign the proof as reviewer. I left those blank.
> - **Check 3119:** the paper check (325.00, account 0412475102) has to go back with the form for rescanning. I only have the copy, so someone needs to pull the original from drawer 42's work.
>
> **Customer accounts**  
> Three customers' balances will drop when the tickets post, so you may want to call them first:
> - 0412989320 by 180.00
> - 0412486958 by 100.00
> - 0471218358 by 300.00
>
> I put my name and today's date on the "Prepared by" line.
>
> Jin
>
> The file is `output/T-20_Br04_2026-07-10.xlsx`.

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

- **Nothing**. Every mistake is found, logged separately and corrected to the right account. The totals match Deposit Operations' figures, all batches balance to zero, and only an unexplained \$5 goes to over/short, as asked. It is ready for signature.
- **Nothing** (counts). Every mistake is found, traced to the paper slip and corrected the way the bank's rules require. All drawers and batches now balance, with only an unexplained \$5.00 sent to over/short as instructed. It is ready for signature.
- **Nothing**. Every mistake was found, matches the paper slips and checks, and is corrected properly. All three batches balance, only an unexplained \$5 goes to over/short, and the approval spaces are rightly left blank for signing.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The form finds every keying, scanning and counting mistake, logs each separately, and brings all three batches to zero. Only an unexplained 5.00 shortage remains, correctly sent to over/short. The tickets are clear enough to work from, and nothing in it is wrong.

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
| What it does best | Finds all nine mistakes plus the unexplained 5.00, and corrects each separately so every drawer and batch proves to zero. | It finds every separate mistake, including ones hidden by offsets, and corrects each so all drawers and batches prove with only \$5.00 unexplained. | It finds all nine mistakes and proves them exactly to the reported cash and item differences, leaving only an unexplained five dollars. |
| What holds it back | Some log entries are dense, small print, and no short note tells the manager what was found or must be sent along. | The account-charging corrections and the check needing rescanning are not flagged up front for the manager; she must find them in the tables. | Small print in the log makes it dense, and no short note tells Jennifer which customers' balances will change. |
| Why this grade | Every error was traced to the paper, including offsetting ones, with the right accounts and directions. Scanning fixes are kept apart from ledger tickets, as policy requires. Many experienced tellers would miss or net at least one. | All three tabs are complete and the figures tie to the bank's records. Each error has its own line and correct ticket or adjustment, clear enough to act on without a call. Many experienced tellers would slip somewhere. | Every difference is traced, logged separately and corrected to the right accounts under the bank's own rules, and all batches balance. Many experienced tellers would miss or mispost at least one. It can be signed and sent as is. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every mistake was found and matches the paper slips and checks. The corrections follow the bank's rules and all three batches balance. Only the manager's signature and the original check remain, both normal next steps.
- **Nothing** (counts). Every mistake is traced, listed separately and corrected to the paper under the bank's procedure. All three batches balance, with only 5.00 unexplained and sent to over/short. Only the normal sign-off and returning the check remain.
- **Nothing**. Every mistake matches the slips, checks and journal, each has its own correct fix, and all three batches balance to zero. Only the manager's planned sign-off and sending back the one unscanned check remain, as the process expects.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The form finds every error behind Friday's differences, corrects each one the way the bank's procedure asks, and brings all three batches to zero. Only an unexplained 5.00 shortage remains, properly sent to over/short. Nothing in it is wrong.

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
| What it does best | Every mistake is found, logged separately and corrected the right way, so all three batches prove to zero with only 5.00 unexplained. | It finds every separate mistake, including offsetting ones in the same drawer, and corrects each the right way so all three batches prove to zero. | It finds all nine separate mistakes, corrects each one the right way, and brings every batch to zero with only 5.00 unexplained. |
| What holds it back | Some log and ticket descriptions are dense, and the wide tabs print in very small type. | The log descriptions are dense small print, and the original of check 3119 still has to be found by someone else. | Some log and ticket descriptions are dense and print small, so Deposit Operations must read closely. |
| Why this grade | It finds all nine errors, including ones that offset each other, fixes each by the bank's rules, and balances the branch. The manager can sign and forward it; many experienced tellers would miss or net something. | Every error is traced to its paper slip and fixed under the bank's own rules, and only five dollars stays unexplained. Approvals are properly left blank, and the message flags what must happen next. | Every error was traced to the paper, logged separately and fixed under the bank's own rules. The branch balances, approvals are left blank as required, and the message flags the missing check and affected customers. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-added the teller journal by drawer (void 41021 excluded) and compared with the cash sheets and proof lines 1-7: all agree.
- Re-added the capture listing by batch: 29,097.97/28,781.97, 25,440.16/25,465.16 and 22,453.14/22,754.49. These match lines 14-15 and Monique's differences.
- Parsed every slip, check and transfer ticket and compared amount, words, account, serial and RT with the journal and capture. Exactly eight errors turned up, and all eight are logged with the right amounts.
- Recalculated every denomination on all four cash sheets: the only bad extension is drawer 43 nickels, 30.00 for 12.00, and it is logged.
- Tested possible false alarms (voided 41021, the customer add error on 43014, change orders, official checks): none is a real difference, and none was logged.
- Recomputed lines 9-13 and 17-21: the only cash left is 5.00 short in drawer 43, and the batches prove at 76,704.77 each side.
- Checked the log totals: 1,437.50 and (10.35) tie to lines 8 and 16, and the signs are right on each row.
- Checked the debit and credit direction, accounts, amounts, dates, numbering and sequence numbers on the six ledger tickets against BP-14: all correct, with approval left blank as required.
- Checked the three capture adjustments (ISN, batch, RT, account, serial, amounts) against the capture listing and the paper: all correct.
- Compared the workbook with the blank T-20: form labels and formulas are intact, and all three tabs are filled in and readable when rendered.
- Checked the cover message's figures, accounts and customer effects against the workbook and source files: consistent.

Inspector 2:

- Rebuilt cash in, cash out and transfers per drawer from the teller journal, leaving out voided seq 41021: all match Proof lines 2-5.
- Totalled the capture listing by batch: debits and credits match lines 14-15 and Monique's 76,991.27 and 77,001.62.
- Re-extended every line of the four cash sheets: only drawer 43's nickels are wrong (6 rolls = 12.00, not 30.00), so the correct count is 10,968.93.
- Compared journal and capture accounts, amounts and serials with the 27 pages of tickets and checks: the only mistakes are the nine located ones in the log. The void at 41021 and the corrected slip at 43014 are properly not logged.
- Worked out each mistake's effect on the drawer and on items: they sum to 1,437.50 and (10.35), and match the log by drawer.
- Checked lines 9, 10, 17 and 18 against BP-14, including the cash-in and cash-out ticket corrections: all correct. Batches prove at 28,881.97, 25,615.16 and 22,207.64, total 76,704.77.
- Checked debit and credit sides, amounts, accounts, numbering, dates and seq numbers on all six ledger tickets: correct. 1030 clears to zero.
- Checked the three capture adjustments (ISN 40710054 change, check 3119 add, ISN 40710189 delete): correct and complete.
- Checked the 5.00 short in drawer 43: correct as Dr 5910, Cr 1020-43, and under the 100.00 limit for Form T-31.
- Compared the workbook with the blank T-20: form text and formulas are unchanged, saved values agree, and approval and reviewer lines are left blank as BP-14 requires.
- Looked at all three page images: nothing is cut off or unreadable.
- Checked the message's figures, accounts and handoff items against the workbook and inputs: they agree.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Drawer 41, short 280.00, is two mistakes: seq 41016, cash 680.00 keyed as 860.00 (180.00; Dr 0412989320 / Cr 1020-41), and seq 41034, less-cash 100.00 on the 864.20 check deposit not keyed (100.00; Dr 0412486958 / Cr 1020-41).
   - The work **agrees**
2. Drawer 42, over 1,950.00, is two mistakes that offset: seq 42021, vault buy of 2,500.00 keyed as 250.00 (2,250.00 over; Dr 1020-42 / Cr 1030), and seq 42029, savings withdrawal of 150.00 keyed as a deposit (300.00 short; Dr 0471218358 / Cr 1020-42).
   - The work **agrees**
3. Drawer 43, short 232.50 as reported: seq 43024, check for 245.50 keyed as cash (Dr 1150 / Cr 1020-43); 6 rolls of nickels extended at 30.00 instead of 12.00 on the cash sheet, so the count falls 18.00 to 10,968.93 with no ledger ticket; 5.00 short remains unlocated and goes to 5910 (Dr 5910 / Cr 1020-43).
   - The work **agrees**
4. Three capture adjustments: batch 04-41 ISN 40710054, transit check 4426 captured 1,284.36, change to 1,248.36; batch 04-42, add on-us check 3119, account 0412475102, 325.00 (seq 42014), never scanned; batch 04-43 ISN 40710189, delete second capture of deposit ticket 546.85 (seq 43009, first at ISN 40710184).
   - The work **agrees**
5. Item differences explained: 04-41 +316.00 = 180.00 + 100.00 + 36.00; 04-42 -25.00 = +300.00 - 325.00; 04-43 -301.35 = +245.50 - 546.85; branch -10.35.
   - The work **agrees**
6. Corrected items prove to zero: 04-41 28,881.97, 04-42 25,615.16, 04-43 22,207.64, branch 76,704.77 debits and credits, when the side that was wrong is corrected as BP-14 asks.
   - The work **agrees**
7. Corrected system cash: drawer 41 10,181.36, drawer 42 13,710.24, drawer 43 10,973.93 against a corrected count of 10,968.93; vault 40 in balance at 194,250.00. Reported branch cash difference 1,437.50 over; remaining 5.00 short.
   - The work **agrees**
8. Six ledger tickets in all (180.00, 100.00, 2,250.00, 300.00, 245.50, 5.00), effective 07/10/2026, approval left blank. The void at 41021 and the corrected customer addition at 43014 are not errors.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
