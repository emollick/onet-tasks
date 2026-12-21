# Build the February 12 bill-pay disbursement run

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Personal Financial Advisors](../README.md) › everyday assignment for O\*NET task 12918

> **O\*NET task:** Open accounts for clients, and disburse funds from accounts to creditors as agent for clients.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work through 49 pages of client bills, decide which to pay, and prepare the payment register, funding transfers and bank ACH file for five family-office clients. |
|:---|:---|
| Employer (invented) | Arroyo Rim Family Office, LLC, El Paso, TX |
| To hand over | Excel disbursement run workbook (five tabs) and bank ACH upload CSV |
| Time a person needs from scratch | **5 hours** (three estimates: 5, 5, 5.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Denise Burton <dburton@arroyorimfo.com>  
> **To:** Bobby Soto <bsoto@arroyorimfo.com>  
> **Cc:** Samantha Tidwell <stidwell@arroyorimfo.com>  
> **Date:** Wednesday, February 11, 2026, 5:20 PM  
> **Subject:** February 12 disbursement run, all five clients
>
> Bobby,
>
> Please build tomorrow's disbursement run. I need it by 12:30 so I can approve it and Samantha can release before 2:00.
>
> Samantha scanned every bill we have on hand into one PDF, 49 pages. Bank activity and balances are through close of business today. The client schedules, the payee master, the procedures, the January 22 run and this week's portal messages are in the folder too.
>
> Send me two files:
>
> 1. Run_2026-02-12.xlsx. Use the same five tabs and columns as the January 22 workbook. I want every scanned bill accounted for, either on the Register or on Not Paid with the reason and the next step.
> 2. ARFO_ACH_20260212.csv, in the layout in section 8 of the procedures. It must tie to the Register to the penny.
>
> A few points:
>
> - Some statements were printed before our January 22 payments posted. Check balances forward against that run.
> - Oscar is paying off the Tundra. Send the exact payoff, not the figure at the bottom of the letter.
> - This is Brenda Mitchell's first run. Her accounts opened on the 3rd, and two of her payees are not in the master yet.
> - Split the Duncan trust payments between principal and income line by line. Laura's accountant works straight from our register.
> - I should be able to follow every transfer from the Cash Position tab. Leave the formulas live.
>
> Leave the approval and release lines blank. I will not sign a run that has a client under minimum or a payment over limit without the approval cited.
>
> Denise

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Balances\_2026-02-11.csv](inputs/Balances_2026-02-11.csv) · CSV table, 1 KB
- [Bank\_Activity\_2026-01-22\_to\_2026-02-11.csv](inputs/Bank_Activity_2026-01-22_to_2026-02-11.csv) · CSV table, 5 KB
- [Client\_Disbursement\_Schedules.docx](inputs/Client_Disbursement_Schedules.docx) · Word document, 39 KB
- [Disbursement\_Procedures.docx](inputs/Disbursement_Procedures.docx) · Word document, 39 KB
- [Payee\_Master.xlsx](inputs/Payee_Master.xlsx) · Excel workbook, 15 KB
- [Portal\_Messages\_2026-02-11.pdf](inputs/Portal_Messages_2026-02-11.pdf) · PDF, 3 KB
- [Run\_2026-01-22.xlsx](inputs/Run_2026-01-22.xlsx) · Excel workbook, 17 KB
- [bills\_received\_thru\_2026-02-11.pdf](inputs/bills_received_thru_2026-02-11.pdf) · PDF, 96 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ARFO\_ACH\_20260212.csv](output/ARFO_ACH_20260212.csv) · CSV table, 1 KB
- [Run\_2026-02-12.xlsx](output/Run_2026-02-12.xlsx) · Excel workbook, 23 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Denise,
>
> The February 12 run is ready for your approval: 39 payments totaling **\$77,700.18**. All 49 scanned pages are accounted for, 39 on the Register and 10 on Not Paid. The approval and release lines are blank.
>
> | Method | Count | Amount |
> |---|---|---|
> | ACH (ties to the bank file) | 20 | \$23,684.34 |
> | Mailed check | 17 | \$38,497.89 |
> | Courier check | 2 | \$15,517.95 |
>
> **Cash.** Every client ends at or above minimum.
>
> | Client | This run | Transfer in | Projected | Over minimum |
> |---|---|---|---|---|
> | Long | \$8,447.70 | \$5,000.00 money market | \$4,156.02 | \$156.02 |
> | Valdez | \$20,712.39 | \$2,000.00 money market, \$5,000.00 Tidemark (arrives 2/13) | \$7,693.92 | \$193.92 |
> | Martinez | \$11,801.10 | \$5,000.00 money market | \$10,480.54 | \$480.54 |
> | Duncan | \$32,532.83 | \$21,431.94 principal reimbursement | \$5,527.13 | \$527.13 |
> | Mitchell | \$4,206.16 | None | \$20,793.84 | \$15,793.84 |
>
> **Payments over limit, approvals cited**
> - **Sierra Crest, \$5,585.00:** standing approval dated 11/20/2025, up to \$5,800.
> - **Tundra payoff, \$14,390.45:** portal message 2/10, up to \$14,450.
> - **Sun Ridge final, \$18,750.00:** portal message 2/9.
>
> **Your points**
> - **Tundra:** the payoff is the letter's \$14,382.17 plus three days at \$2.76, through delivery on Friday, February 13. If delivery slips, the check is short by \$2.76 a day.
> - **Balances forward:** I paid only the new charges to Mundy Park (\$143.72), Upper Valley (\$225.00) and Thunder Mesa (\$1,000.68).
> - **Western Frontier Life:** this goes by courier because a mailed check would miss the February 17 due date.
> - **Duncan:** the split is \$21,431.94 principal and \$11,100.89 income. The accounting fee and trustee compensation are half and half.
> - **Mitchell:** the auto premium is paid in full at \$1,042.00, as she asked.
>
> **Held**
> - **Borderland Imaging, \$486.00:** Medicare and the supplement have not finished with the claim.
> - **Desert Basin draw 2, \$12,400.00:** Mr. Martinez asked us to hold it. His release message must also approve the amount, because it is over his limit.
> - **Rio Vista, \$1,676.00:** this is billed to Mr. Mitchell alone, so it goes to estate counsel.
>
> **Before release**
> 1. **Lien waiver:** Laura says she dropped off the Sun Ridge waiver, but it is not in the scan. Please have Samantha confirm it is in the file.
> 2. **New payees:** Samantha needs to set up Vista del Rey Family Dentistry (\$194.00) and Campo Santo Memorials (\$1,840.00).
> 3. **Mitchell Visa:** the ACH reference is "ending 9014", the only number in the master. Samantha should confirm the bank will accept it.
>
> **To watch**
> - **Tierra Grande autopay:** we have only Mr. Valdez's message that the February 20 draft is cancelled. If it runs anyway, the \$612.40 puts him \$418.48 under minimum.
> - **Uncleared checks:** Podiatry Group #2139 (\$75.00, January 8), Casa Clara #3311 (\$480.00) and Blue Agave #4877 (\$310.00) are still out. I suggest we ask the payees whether they received them.
>
> I added the autopay list and the transfer math below the main table on Cash Position. The Transfers tab draws from it with live formulas.
>
> Files are in output/:
> - Run_2026-02-12.xlsx
> - ARFO_ACH_20260212.csv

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

- **Nothing**. All 49 scanned bills are accounted for. Amounts, dates, approvals, holds, trust splits and the truck payoff match the source papers, every client stays above minimum, and the bank file matches the register to the penny.
- **Nothing** (counts). All 49 bills are accounted for, the amounts match the scans, and the truck payoff is exact. Every client stays above minimum, over-limit payments cite approvals, and the bank file matches the register to the penny.
- **Nothing**. All 49 scanned pages are accounted for, the amounts match the bills, the truck payoff is exact, every account stays above its minimum, approvals are cited, and the bank payment file matches the register to the penny.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The payment run is ready for approval review. All 49 scanned pages are accounted for, the bank file matches the register to the penny, every client stays above minimum, and each over-limit payment cites its approval. Checking against the bills turned up no errors.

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
| What it does best | Every one of the 49 bills is handled correctly, and each transfer can be traced through live formulas to the penny. | Every payment, hold, transfer and trust split checks out against the bills and procedures, and the bank file ties to the Register to the penny. | Every one of the 49 scans is placed correctly, and each funding transfer traces through live formulas from bank balance to final amount. |
| What holds it back | The two new payees are marked NEW, but nothing gives Samantha their addresses or flags the setup needed before release. | It flags little for the approver up front, such as the two new payees needing setup before release or thin cushions over minimum. | It does not flag the two new payees' remittance addresses or the Tidemark next-day arrival for Samantha's attention before release. |
| Why this grade | It avoids every trap: old balances, the truck payoff, courier timing, held bills, the trust split and two-source funding. The bank file ties exactly, so Denise could approve it as is. Most professionals would slip somewhere. | All 49 scans are accounted for. The traps (old balances, truck payoff date, holiday, couriered premium, estate bill, pool hold) are handled correctly, and live formulas show how each transfer was figured. Denise could approve it as is. | The traps are all handled: old balances removed, truck payoff exact at \$14,390.45, trust payments split correctly, holds explained, minimums restored. The bank file matches the register to the penny, so Denise could approve it as is. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 49 scanned pages are accounted for, amounts match the bills and rules, the bank file ties to the penny, every client stays above minimum, and over-limit approvals are cited. Remaining checks are the office's normal release steps.
- **Nothing** (counts). Every bill is accounted for, amounts match the scans, the bank file ties to the penny, every client stays above minimum, and over-limit payments cite approvals. The remaining checks are Denise's and Samantha's normal approval and release steps.
- **Nothing**. All 49 bills are accounted for, amounts match the bills, the bank file ties to the penny, every client stays above minimum, and over-limit payments cite approvals. Remaining checks are the office's normal approval and release steps.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The payment run is ready to approve: all 49 scanned pages are accounted for, the bank file matches the register to the penny, and every client stays above minimum. The loan payoff, trust split, holds and approvals all check out, and nothing is wrong.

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
| What it does best | Every bill, payoff, prior balance, trust split and transfer is right, and the bank file ties to the register to the penny. | Every bill, payoff, trust split and transfer is right, and the bank file ties to the Register to the penny. | Every payment, hold, trust split and transfer follows the firm's procedures, and the bank file matches the register to the penny. |
| What holds it back | The cover message is dense, and a few pre-release checks appear only there, not in the workbook. | The covering message is long for a same-day approval, and a few items to confirm appear only there, not in the workbook. | The Cash Position tab carries extra tables beyond the January layout, and the cover message is fairly dense for a same-day approval. |
| Why this grade | All 49 bills are handled correctly, traps such as already-paid balances and the bank holiday are caught, transfers can be traced through live formulas, and approvals are cited. The approver could sign it as it stands. | All 49 scans are correctly paid, held or carried forward. Old balances, the truck payoff, the holiday and minimum balances are handled properly, with live formulas. Most professionals would slip on at least one of these. | All 49 pages are accounted for, the truck payoff and two-source transfer are right, and approvals are cited. It also flags a missing lien waiver and other release risks many preparers would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Matched all 49 scans to the workbook by script: 39 on Register and 10 on Not Paid, with none missing or duplicated. Client, bill date, due date and amount agree with the scans.
- Checked the amounts that differ from the face of the bill. Mundy Park \$143.72, Upper Valley \$225.00 and Thunder Mesa \$1,000.68 are new charges only, and Sandhill is the \$1,042.00 pay-in-full price. All are right.
- Recalculated the Tundra payoff: \$14,382.17 plus 3 days at \$2.76 is \$14,390.45. It goes by courier, arrives 2/13 and is within the \$14,450 approval.
- Recomputed the dates around the 2/16 bank holiday: ACH and courier 2/13, mail 2/20, pay-through 3/5. Western Frontier (due 2/17) is the only bill a mailed check would miss. Target runs for the carried-forward bills are right.
- Checked payee IDs, methods, categories and account references against the Payee Master. All agree, and the two new payees are marked NEW and paid by check.
- Checked the check numbers against each account's last check: 2146, 3312, 4879, 1563 and 1001 onward are in sequence.
- Checked every payment against its client limit. Only Sierra Crest, the Tundra and Sun Ridge are over, and each has a valid approval cited.
- Recalculated the Duncan split: principal \$21,431.94 and income \$11,100.89. The reimbursement is the exact principal total.
- Rebuilt cash for all five clients, including uncleared checks, autopays and transfers. Projected balances and the \$500-multiple transfers match, funding order is right, and the \$1,000 money market floor is kept.
- Compared the ACH file with the Register: 20 rows in register order, with matching accounts, payees, amounts and dates. The trailer of \$23,684.34 ties.
- Traced the workbook formulas: they are live, show no errors, and the tabs and columns match the January 22 workbook. Approval and release lines are blank.
- Checked the holds and the figures in the message against the portal messages, schedules and bank activity. All are supported, including the \$418.48 shortfall if the Tundra draft still runs.

Inspector 2:

- Read the brief, procedures, client schedules, payee master, portal messages, bank activity, balances, January 22 run and all 49 scanned pages, and worked out the run independently before comparing. It matched.
- Pay-through date: the fifth banking day after 2/26 is 3/5/2026. Every bill on the Register is due by then, and all three carried-forward bills fall after it with correct target runs.
- All 49 scans appear exactly once, 39 on the Register and 10 on Not Paid.
- Bill dates, due dates and amounts for all 39 Register lines match the scans, including the three net-of-prior-balance amounts (\$143.72, \$225.00, \$1,000.68).
- Tundra payoff: \$14,382.17 plus 3 days at \$2.76 is \$14,390.45, through receipt on 2/13. It goes by courier and is within the \$14,450 approval.
- Payee IDs, active status, payment methods and category codes match the payee master. The two new payees are entered as NEW and paid by check.
- Check numbers continue correctly from each account's last check, and Mitchell starts at 1001.
- Arrival dates allow for the 2/16 bank holiday. Western Frontier is the only ordinary bill that needs a courier.
- Payments over limit: only Sierra Crest, the Tundra payoff and Sun Ridge, each with a valid approval cited.
- Duncan split: \$21,431.94 principal and \$11,100.89 income, correct line by line. The loan interest of \$893.06 recalculates.
- Outstanding checks #2139, #3311 and #4877 are the only uncleared ones in the bank activity.
- Cash position, autopays and transfers recalculated for all five clients. Every client ends at or above minimum, with the correct funding order and \$500 multiples.
- Recalculated the workbook in LibreOffice. All formulas are live, with no errors and no differences from the saved values.
- ACH file: 20 rows in Register order totalling \$23,684.34. Account numbers, references, settlement date and trailer are correct and tie to the Register.
- Checked the figures and claims in the cover message against the workbook and inputs, including the \$418.48 shortfall if the Tundra draft runs. All agree.
- Viewed the page images of the Register, Cash Position and Not Paid tabs. Nothing is cut off or overlapping, and the approval and release lines are blank as asked.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Run total: 39 payments, \$77,700.18. ACH 20 / \$23,684.34; mailed checks 17 / \$38,497.89; courier 2 / \$15,517.95. Clients: LONG 5 / \$8,447.70; VALD 9 / \$20,712.39; MART 9 / \$11,801.10; DUNC 8 / \$32,532.83; MITC 8 / \$4,206.16. Pay-through date is March 5, 2026 (fifth banking day after the Feb 26 run). The ACH file has 20 rows, effective 20260213, trailer total 23684.34.
   - The work **agrees**
2. Tundra payoff: \$14,390.45 = \$14,382.17 + 3 days x \$2.76 (Feb 10 to courier delivery Feb 13). Courier check 3312, approved by Oscar Valdez's Feb 10 portal message (cap \$14,450). The \$612.40 Feb 20 autopay is cancelled and is not counted in cash.
   - The work **agrees**
3. New charges only where the statement predates the January 22 payment: Mundy Park Pharmacy \$143.72 (not \$272.07), Upper Valley Grounds \$225.00 (not \$450.00), Thunder Mesa Country Club \$1,000.68 (not \$2,143.44).
   - The work **agrees**
4. Nine bills not paid. Autopay: Valdez Visa \$3,266.91, Martinez Crossfield card \$9,482.17, Martinez mortgage \$4,916.33. Held: Borderland Imaging \$486.00 (insurance pending), Desert Basin Pools draw 2 \$12,400.00 (client's instruction), Rio Vista Medical Center \$1,676.00 (late husband's bill, to estate counsel). Carried: Valdez umbrella \$612.00 and Caballo Lake storage \$165.00 to the Feb 26 run; Mitchell property tax installment 2 \$1,212.37 to the March 12 run. Page 6 of the scan is an EOB, not a bill; it supports paying Mesa Hills Cardiology \$164.38 (Part B deductible).
   - The work **agrees**
5. Duncan trust split: principal \$21,431.94 (trustee fee \$900.00, roof \$18,750.00, CPA \$675.00, loan principal \$1,106.94); income \$11,100.89 (trustee fee \$900.00, insurance \$7,964.00, HVAC \$418.00, CPA \$675.00, loan interest \$893.06, electric \$156.23, water \$94.60).
   - The work **agrees**
6. Transfers: LONG \$5,000 from x4425; VALD \$2,000 from x5110 (leaves \$1,215.40, above the \$1,000 floor) and \$5,000 from Tidemark 7731-0619, available Feb 13; MART \$5,000 from x6248; DUNC \$21,431.94 from x7716; MITC none.
   - The work **agrees**
7. Projected checking balances after transfers: LONG \$4,156.02; VALD \$7,693.92; MART \$10,480.54; DUNC \$5,527.13; MITC \$20,793.84. Outstanding checks deducted: 2139 \$75.00 (LONG), 3311 \$480.00 (VALD), 4877 \$310.00 (MART). Autopays Feb 12-26 deducted: LONG \$280.10, VALD \$3,266.91, MART \$9,482.17; the mortgages draft March 2 and fall outside the window.
   - The work **agrees**
8. Western Frontier Life \$1,127.50 goes by courier: a mailed check would arrive Feb 20 (Feb 16 is a bank holiday), after the Feb 17 due date. Sandhill auto is paid in full at \$1,042.00. Vista del Rey Dentistry \$194.00 and Campo Santo Memorials \$1,840.00 are NEW payees, paid by check. Over-limit payments and their approvals: Sierra Crest \$5,585.00 (standing, to \$5,800), Tundra payoff (Feb 10 message), Sun Ridge Roofing \$18,750.00 (Laura Duncan, Feb 9 message).
   - The work **agrees**

</details>

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/12918-build-the-february-12-bill-pay-disbursement/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/12918-open-duplex-account-and-schedule-clients/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
