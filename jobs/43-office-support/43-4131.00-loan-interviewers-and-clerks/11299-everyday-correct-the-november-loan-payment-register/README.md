# Correct the November loan payment register

[All jobs](../../../README.md) › [Office support](../../README.md) › [Loan Interviewers and Clerks](../README.md) › everyday assignment for O\*NET task 11299

> **O\*NET task:** Calculate, review, and correct errors on interest, principal, payment, and closing costs, using computers or calculators.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Recalculate a church loan fund's November payments, correct the posting errors, and work out construction interest bills and new payments for six rate-change loans. |
|:---|:---|
| Employer (invented) | Stillwater Church Extension Fund, Dayton, OH |
| To hand over | Excel workbook |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#loan-servicing** | Stillwater Church Extension Fund, Dayton | Tuesday, December 8, 2026
>
> **Thuy James** 9:12 AM  
> morning Dakota! got a November cleanup for you. First month on LoanPoint and it's not pretty. Somebody keyed the rate changes as 11/1 instead of 12/1, and that's not the only thing off
>
> **Edward Rodriguez** 9:15 AM  
> yeah, the register comes to \$129,960.75 in payments and I only deposited \$122,826.28. My log ties to the bank, so go by that. Also a few of the improvement loans show 30 days of interest no matter when the check came in
>
> **Marcus Perkins** 9:18 AM  
> draw record is up to date through 11/30, use my wire dates and net amounts
>
> **Thuy James** 9:21 AM  
> thx both. Dakota, can you go through every November transaction, refigure it, and fix what's wrong? October balances are good, start from those. One Excel workbook please, with:
>
> - the corrected November register, all loans, tied to Edward's deposits
> - the correcting entries, reversals and reposts, in the order you'd key them, with a few words on why for each
> - 11/30 balances by loan, LoanPoint vs. corrected: principal, late charges due, unapplied, next due
> - November interest bills for the four construction loans
> - the new January 1 payments on the six rate-change loans. Hopewell Grove came out at almost \$9,000, which can't be right lol
>
> **Thuy James** 9:23 AM  
> I'll approve the entries and key them myself, so they need to be ready to go. December receipts are on hold till these are in, don't worry about those. The borrower statements, construction bills and rate notices all wait on your numbers too. End of day Thursday would be great, the rate notices have to mail next week
>
> **Thuy James** 9:24 AM  
> everything's in the folder: October loan master, receipts log, LoanPoint register and month-end reports, draw record, Michelle's rate memo, and Section 4 of the procedures. Thank you!! ☕

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Construction\_Draw\_Record\_2026-11-30.pdf](inputs/Construction_Draw_Record_2026-11-30.pdf) · PDF, 5 KB
- [LoanPoint\_Month\_End\_Reports\_2026-11-30.xlsx](inputs/LoanPoint_Month_End_Reports_2026-11-30.xlsx) · Excel workbook, 11 KB
- [LoanPoint\_Transaction\_Register\_Nov2026.csv](inputs/LoanPoint_Transaction_Register_Nov2026.csv) · CSV table, 8 KB
- [Loan\_Master\_2026-10-31.xlsx](inputs/Loan_Master_2026-10-31.xlsx) · Excel workbook, 11 KB
- [Loan\_Servicing\_Procedures\_Sec\_4.pdf](inputs/Loan_Servicing_Procedures_Sec_4.pdf) · PDF, 4 KB
- [Rate\_Change\_Memo\_2026-10-29.docx](inputs/Rate_Change_Memo_2026-10-29.docx) · Word document, 37 KB
- [Receipts\_Log\_Nov\_2026.xlsx](inputs/Receipts_Log_Nov_2026.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LoanPoint\_November\_2026\_Corrections.xlsx](output/LoanPoint_November_2026_Corrections.xlsx) · Excel workbook, 53 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Morning Thuy, the November workbook is ready, with 43 correcting entries in keying order for you to approve. The corrected register ties to Edward's \$122,826.28 to the penny. LoanPoint's balances plus the entries land on the corrected 11/30 balance for every loan.
>
> | | LoanPoint | Corrected |
> |---|---|---|
> | November payments | \$129,960.75 | \$122,826.28 |
> | Principal, 11/30 | \$10,237,734.75 | \$10,222,448.86 |
> | Late charges due | \$178.42 | \$240.83 |
> | Unapplied | \$7,000.00 | \$0.00 |
> | Construction interest bills | \$11,283.05 | \$11,058.79 |
>
> **The \$7,134.47 over Edward's deposits** comes from three things:
> - St. Cyprian's ACH was posted twice (\$4,561.02).
> - Greater Bethesda's returned check was never posted (\$2,528.45).
> - Northridge's check was keyed \$45.00 too high.
>
> The other errors are listed on the first sheet.
>
> **New January 1 payments**
>
> | Loan | New payment |
> |---|---|
> | Hopewell Grove | \$3,325.97 |
> | Pleasant Run | \$1,396.03 |
> | Cornerstone | \$2,840.80 |
> | Bright Morning | \$1,976.19 |
> | Faithful Servants | \$1,437.83 |
> | Old Mill | \$3,618.02 |
>
> LoanPoint spread Hopewell over the 60 months to its balloon instead of the 240 left in its amortization. The notices have to be mailed by Thursday, December 17.
>
> **Before you key,** fix these in LoanPoint:
> 1. Move the rate change date to 12/1 on the six loans, or the reposts will come out wrong again.
> 2. Check the interest method on 30211, 30218 and 30243. Their interest looks like it was figured 30/360 instead of actual/365.
> 3. Set Hopewell's amortization end to 12/1/2046 before you rerun the payments.
>
> **When you key December,** the 12/1 installments on those six loans still take the old rate and old payment.
>
> **Please check when you approve:** Greater Bethesda now owes a \$101.14 late charge. The replacement check came in 11/23 and covered only the installment, so the charge stays on the loan.
>
> **Also worth knowing:**
> - Emmaus Road hasn't paid November, and Unity Temple hasn't paid its November 10 installment.
> - Trinity Hills' construction loan matures January 1 with \$367,355.00 outstanding. I found nothing in the folder about a conversion or payoff.
>
> I left the prepared-by and approved-by lines blank on the entries sheet.
>
> The workbook is `output/LoanPoint_November_2026_Corrections.xlsx`.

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

- **Nothing**. All five requested pieces are there. The register matches the bank deposits, the entries lead to the corrected balances, and the bills and new payments agree with my own recalculation. The manager can approve and key from it.
- **Nothing** (counts). Every November error is found and fixed under the Fund's own rules. Payments match the bank deposits to the cent, the entries are ready to key in order, and the bills and new payments check out.
- **Nothing**. The register matches the bank deposits to the cent, and the correcting entries lead to the corrected balances. I recalculated the construction bills and six new payments and they agree. Entries are in order, explained and ready to key.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook corrects all 20 loans that were wrong and leaves the other 26 alone. It ties to the bank deposits and gives entries ready to key, with right balances, construction bills and new payments. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds every November error and turns them into 43 ready-to-key entries whose ending balances tie to the deposits and the loan records. | Every November error is found and turned into 43 ordered, ready-to-key entries that tie exactly to the bank deposits and corrected balances. | Every posting error is found and turned into 43 numbered, ready-to-key entries with running balances that prove out to the corrected trial balance and the deposits. |
| What holds it back | The register and entry sheets are very wide, so they print small and are tiring to read on paper. | The register and entry sheets are wide and dense, so they print very small and take some effort to read on paper. | The register and entries sheets are very wide, so they print small, and the keyed entry amounts are typed values rather than linked to the register. |
| Why this grade | All five requested pieces are there and the figures I checked are right. It also warns which system settings to fix before keying and what totals to expect afterward, which most clerks would leave out. | I recomputed the construction bills and new payments and they match. Deposits tie to the cent, and subtle errors such as drop-box dates and the bounced check are caught. The manager can approve and key it directly. | All five requested pieces are there and correct, and they tie to the bank deposits to the penny. It also flags system settings to fix before keying, which many experienced clerks would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Payments match the bank deposits to the penny, every correction follows the fund's written rules, and my recalculation of the construction bills and new loan payments agreed. The entries are ready to approve and key.
- **Nothing** (counts). Payments match the bank deposits to the penny, all the errors are caught, and the bills and new payments recompute correctly. The 43 entries are in a workable order with reasons, ready for her to approve and key.
- **Nothing**. The corrected payments match the bank deposits to the penny. The new loan payments and construction bills agree with my own recalculation, and the 43 entries are complete, explained and in order for the manager to approve and key.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook finds every posting error, ties November receipts to the bank deposits to the penny, and gives ready-to-key entries with correct balances, construction bills and new January payments. Nothing in it was found to be wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds every posting error and turns them into 43 ready-to-key entries that prove out, loan by loan, to the corrected balances. | It finds every November posting error and gives 43 ready-to-key entries that land exactly on the corrected balances and the bank deposits. | Finds every LoanPoint error and gives 43 ready-to-key entries that land each loan on its corrected balance and tie to the deposits. |
| What holds it back | The register and entries sheets are wide and dense, so they print in very small type. | The register and entries sheets are very wide, so they print in tiny type and are hard to read on paper. | The register and entries sheets are very wide, so they print small and take some effort to read on paper. |
| Why this grade | Deposits match to the penny, and the bills and new payments agree with my own recalculation. It also warns which system settings to fix first, so the manager can approve and key straight away. Most clerks would miss something. | All five requested pieces are there and the figures I recomputed were right. It also warns which system settings must be fixed first, so the errors won't recur. Most experienced clerks would miss at least one item. | The construction bills, new payments and deposit total I rechecked were right, and subtle errors were caught. It also warns which system settings to fix before keying. Most experienced clerks would miss something here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 59 corrected register lines from the October loan master, receipts log, draw record and Section 4: interest, principal, late charges and running balances all match.
- Deposits: the corrected register totals 122,826.28, equal to the receipts log. The 7,134.47 overage breaks down as 4,561.02 + 2,528.45 + 45.00, correct.
- Checked every line marked OK against the LoanPoint register: amounts, interest, principal, late charges, balances and dates all agree.
- Checked all 22 reversals and the returned item against the original LoanPoint transactions: numbers, amounts and splits match. The reposts foot, and the order within each loan works.
- Ran LoanPoint balances plus the 43 entries: principal 10,222,448.86, late charges 240.83 and unapplied 0.00, matching the corrected balances by loan.
- Late charges: Living Branch (received 11/16) and the Harmony Creek roof loan were on time. Greater Bethesda owes 101.14, and the Emmaus Road, Iglesia, First Reformed and Unity Temple charges stand. All handled correctly.
- Next due dates: 20437 and 20440 go back to 12/1 and 30207 moves up to 12/10, correct. The other loans are unchanged.
- Refigured the construction bills on actual/360 from wire dates and net draws: 5,237.26, 2,510.83, 2,265.28 and 1,045.42, total 11,058.79. All match.
- Refigured the January 1 payments after the 12/1 installment at the old rate: 3,325.97, 1,396.03, 2,840.80, 1,976.19, 1,437.83 and 3,618.02. All match, and terms and capped rates agree with the memo.
- Notice deadline of Thursday, December 17, 2026 is 15 days before January 1, correct.
- Checked formulas and the check cells on the first sheet: they are live, link to the right rows and come to zero.
- Looked at the page images of five of the seven sheets (not the Deposit Tie-Out, whose figures were checked from the cells): no cut-off figures, overlaps or error values. All five requested parts are there.

Inspector 2:

- Refigured every November receipt from the October balances with my own code (30/360 on BLD, actual/365 on IMP). Interest, principal and ending balance match the corrected register on every loan; total principal is 10,222,448.86.
- Compared all 49 receipts-log lines with the Deposit Tie-Out: every date, reference and amount matches. The total is 122,826.28, and the 7,134.47 overage breaks down to 4,561.02 + 2,528.45 + 45.00.
- Checked all 22 reversals and the returned-item entry against the LoanPoint register: transaction number, loan, reference and every amount match with signs flipped. Reversals carry the original effective date, and the return is correctly dated 11/10.
- Checked the 17 reposted payments, the added late charge and the 2 draws for credit date, days, interest and order within each loan. All are right, and the running balances land on the corrected 11/30 balances.
- Tested late charges against Sections 4.5 to 4.7. Reversing Living Branch and Harmony Creek, and adding 101.14 on Greater Bethesda, are right. The total of 240.83 is right.
- Checked next-due dates. Moving 20437, 20440 and 30207 is right, and the others are correct.
- Refigured the construction bills day by day on actual/360 using the draw record's wire dates and net amounts: 5,237.26, 2,510.83, 2,265.28 and 1,045.42, total 11,058.79. All match.
- Refigured the six January 1 payments from the post-12/1 principal, approved rates and remaining amortization months (Hopewell 240). All six match to the cent.
- Checked new rates and caps against the rate memo, and the notice deadline (15 days before 1/1 is Thursday, December 17). All correct.
- Confirmed that every LoanPoint transaction number is accounted for in the corrected register or its list of removed items.
- Checked the figures and claims in the message against the workbook and inputs. They agree.
- Looked at 8 of the 11 page images, covering every sheet. No cut-off, overlapping or unreadable content found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Control totals: corrected November receipts net to 122,826.28 (ties to receipts log, after the 2,528.45 NSF), split interest 50,663.96, principal 72,034.31, late charges collected 128.01, unapplied 0.00. LoanPoint shows 129,960.75 / 55,582.49 / 67,178.42 / 199.84 / 7,000.00. The 7,134.47 receipts difference = duplicate 4,561.02 (20437) + unreversed NSF 2,528.45 (20440) + keying error 45.00 (20541).
   - The work **agrees**
2. 11/30 corrected principal totals 10,222,448.86 against LoanPoint 10,237,734.75: 9,910,147.17 + November draws 384,336.00 - principal received 72,034.31. Late charges due total 240.83 (20440 101.14, 20461 51.89, 20502 43.16, 30240 44.64) against 178.42.
   - The work **agrees**
3. Rate-change loans: November installment covers October at the OLD rate, so all six payments are reversed and reposted. Principal LoanPoint -> corrected: 20474 466,016.02 -> 465,432.74; 20479 128,018.06 -> 125,870.60; 20483 335,671.47 -> 335,250.80; 20488 217,101.77 -> 216,829.55; 20520 171,746.56 -> 171,836.31; 20524 513,307.41 -> 513,682.55. 20479 also has 2,000.00 moved from unapplied to principal.
   - The work **agrees**
4. Other building loans: 20431 111,911.56 -> 112,497.34; 20437 560,633.03 -> 562,498.74; 20440 236,933.28 -> 238,196.31; 20455 209,125.34 -> 209,053.51; 20470 171,557.81 -> 166,557.81; 20541 207,412.63 -> 207,457.63. Causes: 585.78 belongs to 30207; ACH posted twice; NSF 11/10 not reversed, 11/23 replacement pays the November installment and a 101.14 late charge is due; received 11/16 so the 87.13 late charge is reversed; 5,000.00 unapplied goes to principal; check keyed 1,694.99 instead of 1,649.99. 20437 and 20440 next due is 12/1/2026, not 1/1/2027.
   - The work **agrees**
5. Improvement loans (actual/365 to date received): 30207 15,530.54 -> 15,031.14; 30211 7,328.50 -> 7,330.84; 30218 5,354.15 -> 5,319.94; 30226 12,262.18 -> 12,254.05; 30243 56,561.33 -> 56,520.45; 30247 6,942.73 -> 6,938.17. 30211, 30218 and 30243 were charged a flat 30 days (should be 32; 17 and 14; 27). 30226 and 30247 were charged to the deposit date (should be 30 and 32 days). 30207's 23.43 late charge is reversed.
   - The work **agrees**
6. Construction interest for November (actual/360 on daily balance): 40031 5,237.26; 40033 2,510.83; 40034 2,265.28; 40036 1,045.42; total 11,058.79 against 11,283.05. 40031 draw 6 bears interest from the 11/12 wire date, not 11/05. 40033 draw 5 is 93,870.00 net of retainage, not 104,300.00, so principal is 481,140.00.
   - The work **agrees**
7. New installments due 1/1/2027 (corrected principal after the 12/1 installment at the old rate, new rate, remaining amortization months): 20474 3,325.97 (464,241.09, 6.000%, 240 mo); 20479 1,396.03 (125,036.80, 6.125%, 120 mo); 20483 2,840.80 (333,966.70, 6.125%, 180 mo); 20488 1,976.19 (215,880.08, 6.250%, 162 mo); 20520 1,437.83 (171,358.38, 6.500%, 192 mo); 20524 3,618.02 (512,893.74, 6.375%, 264 mo). LoanPoint's 8,997.66 for Hopewell Grove (20474) used 60 months to the balloon instead of 240.
   - The work **agrees**
8. Exactly 20 of 46 loans need correction. The rest are right as posted, including 20511 (two installments plus late charge), 20529, 20461, 30240, 30233 (payoff to 0.00), 40034 (25,000.00 paydown) and 40036.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
