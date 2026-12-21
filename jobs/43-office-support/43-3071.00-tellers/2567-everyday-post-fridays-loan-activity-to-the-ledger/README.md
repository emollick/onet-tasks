# Post Friday's loan activity to the ledger

[All jobs](../../../README.md) › [Office support](../../README.md) › [Tellers](../README.md) › everyday assignment for O\*NET task 2567

> **O\*NET task:** Process and maintain records of customer loans.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Bring a small credit union's loan ledger up to date for one payday: payroll and window payments, new loans, payoffs and file changes, all proved to control. |
|:---|:---|
| Employer (invented) | Brighton Park Bakery Workers Credit Union, Chicago, IL |
| To hand over | Excel workbook (updated loan ledger with posting sheet and call list) |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ruth Fernandez <rfernandez@brightonparkbakerscu.org>  
> **To:** Loan desk  
> **Date:** Monday, April 27, 2026, 7:52 AM  
> **Subject:** FW: Credit union deductions, 4/24 check
>
> Doris is out all week so Friday's loan work is yours. I'm between the examiner call and the bank, sorry this is short.
>
> Everything through Thursday is posted. Please take the loan ledger through Friday 4/24: Kedzie's deductions (below), the window loan receipts, Luis's three new loans and his file changes. All of it is attached, plus our posting rules. Vernon already ran the interest.
>
> Send me back one Excel file, the same workbook with every tab brought up to date, saved as loan_ledger_2026-04-24.xlsx. Add two tabs:
>
> - Posting 4-24: how each deduction and receipt was split (interest, principal, late charge, shares, club), proved to Kedzie's total, the teller tape and Control.
> - Call List: for Luis, anyone whose due date is still 4/24 or earlier once you're done, plus anything else he has to follow up on. A few words each on why.
>
> I need it by noon tomorrow. Gary's credit committee meets at 5. I'll send Patricia the 5/8 changes from your Ded Auth tab, so make sure that one is right.
>
> Thanks, Ruth
>
> ---------- Forwarded message ----------  
> **From:** Patricia Bryant, Payroll <pbryant@kedziebaking.com>  
> **Date:** Friday, April 24, 2026, 2:41 PM
>
> Ruth,
>
> Register attached, 42 employees, \$4,048.18. The ACH went out this morning.
>
> - No check: 1850 (medical leave) and 3009 (unpaid time off, back this week).
> - Short checks: 1554 and 3801. We sent what was there.
> - 3944 is doubled. We missed him on 4/10.
> - 3215's last day was 4/17. This is his final check.
>
> Changes for 5/8 by noon Wednesday please.
>
> Patricia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [kedzie\_cu\_deductions\_2026-04-24.csv](inputs/kedzie_cu_deductions_2026-04-24.csv) · CSV table, 1 KB
- [loan\_changes\_we\_2026-04-24.docx](inputs/loan_changes_we_2026-04-24.docx) · Word document, 37 KB
- [loan\_ledger\_2026-04-23.xlsx](inputs/loan_ledger_2026-04-23.xlsx) · Excel workbook, 26 KB
- [loan\_posting\_rules.docx](inputs/loan_posting_rules.docx) · Word document, 37 KB
- [new\_loans\_2026-04-24.pdf](inputs/new_loans_2026-04-24.pdf) · PDF, 7 KB
- [window\_loan\_receipts\_2026-04-24.pdf](inputs/window_loan_receipts_2026-04-24.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [loan\_ledger\_2026-04-24.xlsx](output/loan_ledger_2026-04-24.xlsx) · Excel workbook, 40 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Ruth,
>
> The ledger is posted through Friday 4/24 and everything proves with no differences. It's saved as `loan_ledger_2026-04-24.xlsx`, with the Posting 4-24 and Call List tabs added.
>
> | Proof | Amount |
> |---|---|
> | Kedzie register | \$4,048.18 |
> | Teller tape | \$4,188.47 |
> | Loans tab = Control | \$233,324.49, 52 loans |
>
> Three loans were added (2317, 2318, 2319) and four paid off (2143, 2180, 2253, 2267).
>
> **5/8 changes for Patricia (due noon Wednesday)**
>
> | Clock | Member | Was | 5/8 | Why |
> |---|---|---|---|---|
> | 1204 | Salgado | 88.35 | 20.00 | Loan 2253 paid off |
> | 1520 | Gorski | 102.86 | 127.86 | Shares up to \$65.00 |
> | 1725 | Jefferson | 114.16 | 15.00 | Loan 2143 paid off |
> | 1850 | Holloway | 76.23 | 0.00 | Medical leave; back to 76.23 on 5/22 |
> | 2755 | Weaver | 100.76 | 131.93 | Loan 2319 replaces 2267 |
> | 2916 | Daniels | 75.00 | 210.51 | New loan 2317 |
> | 3215 | Mazur | 103.57 | 0.00 | Left Kedzie |
>
> Mendoza (3944) goes back to his regular 85.00. If everyone gets a full check, the 5/8 register should be 42 employees, \$4,068.20.
>
> **Your decision before Wednesday**
> - Should Patricia double Booker (2018) on 5/8? Our ledger shows payroll missed his 4/10 deduction too, but her note mentions only Mendoza. Friday's deduction covered his 4/10 payment, so 4/24 is still owed. I left him at the regular 105.20. Doubled, he would be 210.40.
>
> **Please check**
> - **Robledo, receipt 48228:** it had no loan number. I posted it to 2262, because "truck loan" and the \$279.14 both match.
> - **Pruitt, loan 2180:** this was paid off with a personal check, so the title is held to 5/4. That date is already in the Released column, but the status still says Held.
> - **Control, 4/24 line:** I left the "By" initials blank for you.
> - **Shares and club:** \$1,386.71 in shares and \$115.00 in club still need to go to the share records, which I didn't have. The \$2,000.00 hold on Gonzalez's shares needs to be placed there too.
>
> **Call List:** seven loans are still due 4/24 or earlier: Sampson, Wrobel, Flowers, Trejo, Turner, Ortega (2287) and Booker. Luis also has Mazur's direct-pay setup, the titles, and two insurance expirations. Kowalczyk's is first, on 5/3.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Payments, payoffs, new loans and file changes are posted under the rules, and every total agrees with payroll, the teller tape and Control. The one blank initials box changes no figure or decision.
- **Nothing** (counts). Every payment, new loan and file change is posted by the rules, and totals match the payroll company, teller tape and control sheet. The deduction list is right. One blank initials box changes nothing anyone does.
- **Nothing**. Every payment, new loan, payoff and file change is posted correctly, and totals match the payroll register, teller tape and control balance. The payroll changes and call list are right. Missing initials on one row change nothing.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the Control tab, the "By" box for April 24 is blank, though every earlier day carries the initials of whoever posted it. The row should be initialed or flagged as awaiting initials; the figures are right. *(missing)*

The verdict: The ledger is correct and ready to use: every payment is split properly, all totals match payroll, the teller tape and Control, and the May 8 deduction changes are right. The only gap is missing initials on Friday's control row.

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
| What it does best | Every deduction and receipt is split correctly under the posting rules and proved to the payroll total, the teller tape and Control with zero differences. | Every payment is split by the posting rules and proved to the payroll total, teller tape and control balance, with all the tricky cases handled correctly. | Every deduction, receipt, payoff and new loan is split by the rules and proved to the register, teller tape and Control with zero differences. |
| What holds it back | The April 24 Control row has no initials, and the 5/8 payroll changes are not pulled into a short list for Ruth. | The April 24 control row has no initials and nothing flags that, a small gap that does not affect any figure. | The April 24 Control row has no initials and nothing says so, leaving one small sign-off for Ruth to chase. |
| Why this grade | All the tricky items (short checks, the doubled deduction, payoffs, the refinance, medical leave, the unnumbered receipt) are handled correctly, everything balances, and the call list is ready to use. Only an initials box is blank. | All the money ties out, short checks, missed payments, payoffs and the refinance are posted correctly, and the payroll changes and call list can be used as they stand. Most experienced clerks would slip somewhere in this much detail. | All the money ties out, and the tricky cases (short checks, missed deductions, a refinance, an unnumbered receipt, medical leave) are handled correctly. Ruth could use it as is; most clerks would slip on at least one. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every payment is split by the house rules, and the totals match the payroll register, teller tape and control sheet. The deduction list for 5/8 is right, and the few open decisions are clearly flagged for Ruth.
- **Nothing** (counts). Every payment, payoff, new loan and file change is posted by the rules, totals match payroll, the teller tape and the control sheet, and the 5/8 deduction list is right. Open questions are clearly flagged.
- **Nothing**. Every payment is split by the credit union's rules, and totals match payroll, the teller tape and the control sheet. The payroll changes are right, and the one open question is clearly put to Ruth.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The ledger is correct and ready to use: every payment, payoff, new loan and file change is posted by the rules, and all totals prove. The 5/8 payroll changes and call list are right, and open questions are clearly flagged.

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
| What it does best | Every deduction and receipt is split by the rules and proves to the payroll total, teller tape and Control with no differences. | Every deduction and receipt is split by the posting rules and ties to the payroll total, teller tape and control with no differences. | Every deduction and receipt is split by the posting rules and proves to payroll, the teller tape and Control with no differences. |
| What holds it back | Pruitt's title shows a future release date while still marked Held, which could confuse someone reading the collateral log alone. | Pruitt's title shows a future release date while still marked Held, and the posting tab is dense to read. | The 5/8 deduction changes are summarised only in the message, so someone using the workbook alone must work them out from Ded Auth. |
| Why this grade | All the money was posted correctly, including the short checks, double deduction, payoffs and refinance. The payroll changes are ready to forward, and it spotted a missed payment the payroll office hadn't mentioned. Most people would slip somewhere. | All the money is posted correctly, including the tricky short checks, payoffs and missed payments. The 5/8 payroll changes are right and listed ready to send, and the one open decision is raised. Most clerks would slip somewhere. | All the tricky items were handled correctly: short checks, a doubled deduction, payoffs, a refinance and medical leave. Everything balances, the payroll changes are right, and it catches a missed deduction that payroll never mentioned. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-split all 42 Kedzie deductions in code under the posting rules: interest 407.10, principal 2,139.37, S1 1,386.71, XC 115.00, total 4,048.18. Matches the submission.
- Short checks (Ortega, Washington), doubled deduction (Mendoza), missed deduction (Booker) and payoffs (Salgado, Jefferson): splits, shares overflow and due dates are all right.
- Re-split all 10 window receipts: interest 286.50, principal 3,881.97, late charges 20.00, total 4,188.47; cash 494.75 and checks 3,693.72. Matches the teller tape.
- Every Loans tab balance compared with my own recalculation: no differences. Total 233,324.49, 52 loans, equals Control.
- Control line for 4/24: new loans 22,850.00, principal 8,516.55, interest 693.60, late charges 20.00. All agree with my recalculation.
- Next Due, Part Pmt, late charge and maturity changes checked for partial, extra-principal, principal-only, paid-ahead and extended loans: all correct.
- New loans 2317, 2318 and 2319 checked against the closing sheets (terms, dates, VIN, insurance, pledge, checks): correct. The 2267 payoff of 2,495.21 agrees.
- Paid 2026 and Collateral: payoff amounts, how paid, release dates (Pruitt's personal check held to 5/4) and the Espinoza insurance renewal are correct.
- Ded Auth for 5/8 rebuilt by effective and ended dates: 42 employees, 4,068.20, with all seven changes as listed in the message.
- Call List: all seven loans due 4/24 or earlier are present with correct amounts owed and days late. Mazur, the titles and the two insurance expirations are listed.
- Formulas in the proof block, totals and Control traced: ranges are correct and every difference is zero.
- Viewed the page images for Loans, Ded Auth, Posting 4-24 and Call List: readable, with no cut-off or overlapping content that loses information.

Inspector 2:

- Recalculated the workbook in LibreOffice: every stored value matches and there are no errors
- Reposted all 42 deductions against the register and the Ded Auth lines: splits match, including the Ortega and Washington short checks, Mendoza double, and the Salgado and Jefferson payoff excess to S1; total \$4,048.18
- Reposted all 10 window receipts: interest, principal, late charges, due dates and Part Pmt are right; total \$4,188.47, cash \$494.75, checks and money orders \$3,693.72
- Control 4/24 line: \$218,991.04 + \$22,850.00 - \$8,516.55 = \$233,324.49, which equals the Loans total; the count of 52 agrees
- New loans 2317, 2318 and 2319 checked against the closing sheets: amounts, terms, maturities, VIN and the \$2,495.21 refinance payoff all agree
- File changes for Holloway, Burnett, Espinoza and Gorski are entered with the right dates and amounts
- Collateral log and Paid 2026: Jefferson released the same day, Pruitt held 10 days to 5/4; other rows are unchanged from the 4/23 file
- Ded Auth lines active on 5/8 rebuilt: 42 employees, \$4,068.20, and every change in the message table agrees
- Call List: the seven loans with Next Due on or before 4/24 match the Loans tab, the amounts owed are right, and Mazur, the titles and the near insurance expirations are covered
- Page images viewed: nothing cut off or overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Control row for 4/24: beginning 218,991.04 + new loans 22,850.00 (14,850 + 2,000 + 6,000) - principal 8,516.55 = ending 233,324.49, equal to the Loans tab total. Interest 693.60, late charges 20.00. Count 53 + 3 new - 4 paid = 52.
   - The work **agrees**
2. Payroll 4,048.18 = loan payments 2,546.47 (interest 407.10, principal 2,139.37) + S1 shares 1,386.71 + Christmas club 115.00. S1 includes payoff excess of 46.64 (Jefferson) and 27.07 (Salgado).
   - The work **agrees**
3. Window 4,188.47 = interest 286.50 + principal 3,881.97 + late charges 20.00 (Bielski 10, Nieto 10). Receipt 48228 'truck loan' with no loan number is Robledo's F-150 loan 2262, not signature loan 2292. Piotrowski's 300.00 is all principal and his due date stays 5/8.
   - The work **agrees**
4. Four loans move to Paid 2026: 2143 Jefferson (PR 52.52), 2253 Salgado (PR 41.28), 2180 Pruitt (window, personal check 2,330.36), 2267 Weaver (REFI to 2319, 2,495.21, after the 75.76 deduction posted). Titles: Jefferson released 4/24; Pruitt 5/4 because of the 10-day hold on personal checks.
   - The work **agrees**
5. Short and doubled deductions: Ortega 139.55 = 108.15 to loan 2199 and 31.40 to loan 2287 (9.87 interest, 21.53 principal, Part Pmt 31.40, due stays 4/24), no shares. Washington 85.76 = 67.76 loan, 18.00 S1, no club. Mendoza 170.00 = two payments and two share deposits, due moves 4/10 to 5/8.
   - The work **agrees**
6. Call list, due 4/24 or earlier after posting: Sampson 2269 (3/15, 10.00 late charge open), Wrobel 2288 (4/8), Flowers 2280 (4/15, Part Pmt 90.00), Trejo 2301 (4/18), Turner 2285, Ortega 2287, Booker 2300 (all 4/24). Also Mazur 2272, who left the company, now direct pay and due 5/8. Holloway is not past due: extension to 5/22. Reasonable extras: Kowalczyk insurance expires 5/3, titles pending on 2315 and 2317.
   - The work **agrees**
7. Ded Auth changes for 5/8: end 2143 (99.16), 2253 (68.35), 2267 (75.76) and all Mazur lines (78.57 + 25.00); add 2317 Daniels 135.51 and 2319 Weaver 106.93; Gorski S1 40.00 to 65.00; Holloway (61.23 + 15.00) off until 5/22. Deductions expected 5/8 total 4,068.20.
   - The work **agrees**
8. Other file changes: Holloway 2283 next due 5/22/26, maturity 7/16/27 to 8/13/27, interest due 9.21 still open. Burnett 2294 next due 5/15/26, maturity 11/15/27. Espinoza insurance 10/30/26. Collateral log gains the 2317 CR-V (Applied) and the 2318 share pledge of 2,000.00.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
