# Build the February 12 bill-pay disbursement run

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 12918 of [Personal Financial Advisors](../../../jobs/13-business-and-finance/13-2052.00-personal-financial-advisors/README.md)

> **O\*NET task:** Open accounts for clients, and disburse funds from accounts to creditors as agent for clients.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/13-business-and-finance/13-2052.00-personal-financial-advisors/12918-everyday-build-the-february-12-bill-pay-disbursement/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Work through 49 pages of client bills, decide which to pay, and prepare the payment register, funding transfers and bank ACH file for five family-office clients. |
|:---|:---|
| Employer (invented) | Arroyo Rim Family Office, LLC, El Paso, TX |
| To hand over | Excel disbursement run workbook (five tabs) and bank ACH upload CSV |
| Time a person needs from scratch | **5 hours** (three estimates: 5, 5, 5.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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
- [Run\_2026-02-12.xlsx](output/Run_2026-02-12.xlsx) · Excel workbook, 22 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Denise,
>
> The February 12 run is ready for your review: 39 payments totaling \$77,700.18. The ACH file has 20 payments for \$23,684.34 and matches the Register line by line. All 49 scans are accounted for, 39 on the Register and 10 on Not Paid.
>
> Every client ends above minimum, and every payment over limit has its approval cited. The approval and release lines are blank.
>
> | Client | This run | Transfers in | Projected balance | Minimum |
> |---|---|---|---|---|
> | LONG | \$8,447.70 | \$5,000.00 | \$4,156.02 | \$4,000 |
> | VALD | \$20,712.39 | \$7,000.00 | \$7,693.92 | \$7,500 |
> | MART | \$11,801.10 | \$5,000.00 | \$10,480.54 | \$10,000 |
> | DUNC | \$32,532.83 | \$21,431.94 | \$5,527.13 | \$5,000 |
> | MITC | \$4,206.16 | none | \$20,793.84 | \$5,000 |
>
> I added the transfer sizing and the autopay list below the main table on Cash Position. The Transfers tab reads its amounts from there.
>
> **Over-limit payments**
> - **Sierra Crest, \$5,585.00:** covered by the 11/20/2025 standing approval, up to \$5,800.
> - **Tundra payoff, \$14,390.45:** covered by Oscar's 2/10 message, up to \$14,450.
> - **Sun Ridge, \$18,750.00:** covered by Laura's 2/9 message.
>
> **What to know before you sign**
> - **Tundra payoff:** The amount is the \$14,382.17 quote plus three days at \$2.76, for delivery Friday the 13th. If the courier slips to Tuesday the 17th, the payoff becomes \$14,401.49 and the check must be reissued. The quote expires on the 20th, so I entered that as the due date.
> - **Tundra autopay:** I left out the \$612.40 draft on 2/20 because Oscar says the credit union confirmed the cancellation. If it runs anyway, he drops to \$7,081.52, under his minimum. Please have someone check his account that day.
> - **Balances already paid January 22:** I paid only the new charges on three statements:
>   - Mundy Park: \$143.72
>   - Upper Valley: \$225.00
>   - Thunder Mesa: \$1,000.68
> - **Duncan trust:** The split is \$21,431.94 principal and \$11,100.89 income. The principal transfer matches to the cent.
> - **Brenda Mitchell:** Her car insurance is paid for six months at the \$1,042.00 discounted price.
> - **Held bills:**
>   - Borderland Imaging is waiting on Medicare and Lone Mesa.
>   - Desert Basin draw 2 is on Gregory's hold. His release message must also approve the \$12,400, which is over his limit.
>   - The Rio Vista hospital bill is in Mr. Mitchell's name and still needs to be forwarded to Pruitt Escajeda.
>
> **For Samantha, before release**
> - **New payees:** Set up Vista del Rey Family Dentistry (2030 Trawood Dr., Ste. B, El Paso 79935) and Campo Santo Memorials (3801 Alameda Ave., El Paso 79905). Both are entered as NEW and paid by check.
> - **Courier checks:** Send no. 3312 to Tierra Grande's Payoff Department with the loan number on its face. Send no. 4881 to Western Frontier, whose \$1,127.50 premium is due on the 17th.
> - **Oscar's Tidemark transfer:** Request the \$5,000 today, because it arrives tomorrow.
> - **Old check:** Marilyn's no. 2139 to the podiatry group (\$75, dated January 8) still has not cleared. It is worth a call.
>
> Files are in /work/output:
> - Run_2026-02-12.xlsx
> - ARFO_ACH_20260212.csv

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 49 bills are accounted for, old balances are removed, and the truck payoff is exact. Every client stays above minimum, over-limit payments cite their approvals, and the bank file matches the register to the penny.
- **Nothing** (counts). All 49 bills are accounted for, and the amounts, payment methods, approvals and trust splits follow the office rules. The bank file matches the register to the penny, and every account stays above its minimum.
- **Nothing**. All 49 scans are accounted for, amounts match the bills, the truck payoff and trust split are right, every client stays above minimum, and the bank file matches the register to the penny. It is ready for approval.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The payment run is ready for approval: all 49 scanned pages are accounted for, the bank file matches the register to the penny, and every client stays above minimum. The truck payoff, trust split, holds and approvals all check out; no errors were found.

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
| What it does best | Every payment, hold, payoff, trust split and transfer checks out against the bills and rules, and the bank file ties to the penny. | Every payment, hold, payoff, trust split and transfer follows the procedures, and the bank file matches the register to the penny. | Every one of 49 bills is correctly placed, and amounts, trust splits, payoff, transfers and bank file all tie to the penny. |
| What holds it back | The two new payees are only marked NEW, with no note reminding Samantha to set them up before release. | The two new payees are marked only NEW, with no address or reminder that they must be set up before release. | Small exceptions, such as two new payees needing setup before release and the Tidemark cash arriving a day later, are not flagged prominently. |
| Why this grade | All 49 scans are accounted for, the traps are handled correctly, approvals are cited, and live formulas show how each transfer was sized. Denise could approve it as it stands; most preparers would slip somewhere. | All 49 scans are accounted for, already-paid balances are removed, the truck payoff is exact, and every client stays above minimum with live, traceable transfers. Most professionals would slip on at least one of these. | It avoids every trap: double-billed balances, the loan payoff date, the cancelled autopay, the late life premium and the late husband's hospital bill. Transfers trace through live formulas, so the approver could sign it as delivered. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Scan coverage: all 49 scans appear exactly once, 39 on Register and 10 on Not Paid
- Pay-through date: worked out as 03/05/2026 (fifth banking day after the 02/26 run, bank closed 02/16); every pay or carry-forward decision agrees, and target runs 02/26 and 03/12 are right
- Balances already paid Jan 22: pharmacy 143.72, grounds 225.00 and country club 1,000.68 are new charges only; correct
- Tundra payoff: 14,382.17 + 3 x 2.76 = 14,390.45, by courier arriving 02/13, under the client's \$14,450 approval; correct
- Other methods and arrival dates: life premium due 02/17 goes by courier; mailed checks arrive 02/20, before their due dates; ACH settles 02/13; correct
- Check numbers: run in sequence from each account's last check, with the new account starting at 1001; correct
- Approvals: the three payments over limit (Sierra Crest, Tundra, Sun Ridge) each cite a dated approval; the rest are within limit
- Duncan trust split: principal 21,431.94 and income 11,100.89, checked line by line against the schedule and the loan notice; correct
- Outstanding checks: 2139 (75.00), 3311 (480.00) and 4877 (310.00) are the only uncleared checks in the bank activity; correct
- Autopays through 02/26: LONG 280.10, VALD 3,266.91 (Tundra draft cancelled), MART 9,482.17; correct
- Transfers: LONG 5,000, VALD 2,000 + 5,000, MART 5,000, DUNC 21,431.94, MITC none; my own figures match and every client ends over minimum
- Formulas: live, ranges cover all rows, and Transfers trace back to Cash Position; run total 77,700.18 ties by method and by client
- ACH file: 20 rows, 23,684.34, in register order, with account numbers, payee IDs and references matching the master; ties to the Register
- Holds: CT scan, pool draw 2 and the late husband's hospital bill are all held with correct reasons and next steps
- Payee IDs, references and category codes agree with the Payee Master; the two unlisted payees are entered as NEW and paid by check
- Approval and release lines are blank; the page images I opened (Register, Cash Position, Not Paid) are readable

Inspector 2:

- Worked out the run on my own from the 49 scans, schedules, master, procedures, portal messages and bank activity. All 39 payments match, for a run total of 77,700.18.
- Pay-through date: next run 02/26, fifth banking day after is 03/05. Every pay and carry-forward decision agrees, and the target runs (02/26, 02/26, 03/12) are right.
- Balances already paid on 01/22 were removed: Mundy Park 143.72, Upper Valley 225.00, Thunder Mesa 1,000.68. All correct.
- Tundra payoff: 14,382.17 + 3 x 2.76 = 14,390.45, sent by courier to arrive 02/13, within the client's 14,450 approval. Correct.
- Delivery: mailed checks arrive 02/20 with the 02/16 closure counted. Western Frontier, due 02/17, correctly goes by courier. ACH settles 02/13.
- Check numbers continue each account's last check (2146, 3312, 4879, 1563), and the new Mitchell account starts at 1001. Correct.
- Duncan split line by line: principal 21,431.94, income 11,100.89. The loan, trustee fee, CPA fee and roof are all split correctly, and the reimbursement is the exact principal total.
- Cash position: outstanding checks 2139, 3311 and 4877 confirmed against bank activity. Autopays due in the window are right, and the cancelled Tierra Grande draft is left out.
- Transfers: LONG 5,000; VALD 2,000 from money market plus 5,000 from Tidemark; MART 5,000; DUNC 21,431.94; MITC none. All match my figures, and every client ends over minimum.
- Recalculated the workbook in LibreOffice: no errors and no differences from the saved values. Transfer formulas trace from Cash Position.
- ACH file: 20 rows in register order, accounts, payee IDs and amounts match the Register, references match the master, and the trailer of 23,684.34 ties to the penny.
- Approvals: every payment over limit cites a standing approval or dated portal message. Approval and release lines are blank.
- Not Paid: 10 items with correct reasons, including the pool draw, CT scan and hospital bill holds. 39 + 10 = 49 scans, none missing or repeated.
- Category codes, bill dates, due dates and payee methods checked against the scans and master: all agree. Page images are readable with no overlaps.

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

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
