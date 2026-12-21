# Recalculate a wraparound loan and its payoff

[All jobs](../../../README.md) › [Office support](../../README.md) › [Loan Interviewers and Clerks](../README.md) › demanding assignment for O\*NET task 11299

> **O\*NET task:** Calculate, review, and correct errors on interest, principal, payment, and closing costs, using computers or calculators.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebuild a seller-financed home loan's payment history from source records, correct the errors, and prepare the payoff statement, reconciliation and memo for an April 30 closing. |
|:---|:---|
| Employer (invented) | Ocotillo Note Servicing LLC, Phoenix, AZ |
| To hand over | Excel recalculation workbook, one-page payoff statement and two-page memo |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **OCOTILLO NOTE SERVICING LLC: WORK ORDER**
>
> **Work order no.:** WO-2026-0163  
> **Opened:** Tuesday, April 14, 2026  
> **Opened by:** Gloria Palmer, Operations Manager  
> **Assigned to:** Loan Clerk  
> **Account:** 20-1174, Valdez / Dunn (Holder: Carl Crabtree)  
> **Property:** 3826 W. Larkspur Drive, Phoenix, AZ 85029  
> **Due:** Thursday, April 16, 2026, end of day  
> **Subject:** Account recalculation and payoff, closing April 30, 2026
>
> The makers are selling the property, and Camelback Ridge Title Agency has requested a payoff statement for a closing on April 30, 2026. Mr. Larson ran a draft from NoteTrak on April 7. It has not been released to title. Company practice requires that any payoff above \$100,000 be recalculated from the source documents before Ms. Welch signs it.
>
> Please recalculate the interest, principal, installments, impounds and charges on this account, correct whatever requires correction, and determine the amount due on April 30, 2026. Work from the loan documents, the Servicing Agreement, the account records and applicable law.
>
> Please deliver the following:
>
> 1. **Recalculation workbook (.xlsx).** It is to contain the recalculated payment history, the payoff computation, the impound account, and a reconciliation from the April 7 draft to your figure showing the dollar effect of each correction. Calculations should be live, so that I can follow them.
> 2. **Payoff statement (.docx or .pdf), one page.** Address it to Nancy Aguilar at Camelback Ridge Title Agency, ready for Ms. Welch's signature. It should answer the questions in her April 8 request.
> 3. **Memorandum to me (.docx or .pdf), no more than two pages.** State what you changed and why, the decisions you made and the basis for them, what Mr. Crabtree will receive after the Palo Cristi Bank loan is paid, how we should answer his April 10 email, and anything that must be done before the statement is released or the account is closed.
>
> I will use the memorandum to brief Ms. Welch and to speak with Mr. Crabtree, so please write it for readers who have not been in the file.
>
> The receipts log covers all accounts in the 20-1100 series from August 2022 forward. Earlier receipts are on paper in off-site storage and are not available for this work order. Please do not contact anyone outside the office while this is open. If something cannot be settled from the file, state the assumption you used and continue.
>
> Gloria Palmer  
> Operations Manager  
> gpalmer@ocotillonoteservicing.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Contact\_notes\_20-1174.txt](inputs/Contact_notes_20-1174.txt) · text, 2 KB
- [Correspondence\_file\_20-1174.pdf](inputs/Correspondence_file_20-1174.pdf) · PDF, 721 KB · marked "simulated" for this repository
- [Crabtree\_email\_041026.eml](inputs/Crabtree_email_041026.eml) · email, 1 KB
- [DRAFT\_payoff\_demand\_20-1174\_040726.pdf](inputs/DRAFT_payoff_demand_20-1174_040726.pdf) · PDF, 3 KB
- [NoteTrak\_export\_20-1174.xlsx](inputs/NoteTrak_export_20-1174.xlsx) · Excel workbook, 14 KB
- [Note\_DeedOfTrust\_Modification\_20-1174.pdf](inputs/Note_DeedOfTrust_Modification_20-1174.pdf) · PDF, 8 KB
- [PaloCristiBank\_payoff\_letter\_7730-41926.pdf](inputs/PaloCristiBank_payoff_letter_7730-41926.pdf) · PDF, 3 KB
- [Servicing\_Agreement\_20-1174.docx](inputs/Servicing_Agreement_20-1174.docx) · Word document, 37 KB
- [Title\_payoff\_request\_040826.eml](inputs/Title_payoff_request_040826.eml) · email, 1 KB
- [cash\_receipts\_log\_all\_accts\_0822-0426.csv](inputs/cash_receipts_log_all_accts_0822-0426.csv) · CSV table, 104 KB
- [disbursement\_register\_20-1174.csv](inputs/disbursement_register_20-1174.csv) · CSV table, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_WO-2026-0163.docx](output/Memo_WO-2026-0163.docx) · Word document, 41 KB
- [Payoff\_Statement\_20-1174.docx](output/Payoff_Statement_20-1174.docx) · Word document, 38 KB
- [Recalculation\_20-1174.xlsx](output/Recalculation_20-1174.xlsx) · Excel workbook, 119 KB

Memo\_WO-2026-0163.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_WO-2026-0163.docx, page 1" width="300"></a>

Payoff\_Statement\_20-1174.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Payoff_Statement_20-1174.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Ms. Palmer,
>
> I've prepared the recalculation workbook, the one-page payoff statement for Ms. Welch's signature, and the two-page memorandum. **The payoff at April 30, 2026 is \$210,670.28, not the draft's \$231,214.96.** The per diem is \$45.80.
>
> **Why it changed.** The workbook reproduces NoteTrak's balance to the cent, then corrects it one step at a time. The largest items are:
> - **Military interest cap, \$10,002.76 lower.** Mr. Valdez sent us active-duty orders in November 2023. Federal law caps the loan at 6% from October 10, 2023 through September 27, 2025. We filed the orders and never acted on them.
> - **Prepayment premium, \$7,314.31 lower.** It expired September 15, 2025.
> - **Two misposted checks.** The makers' August 2023 check went to account 20-1147. In November 2024 a check for that account was credited here.
>
> **What Mr. Crabtree receives.** He nets \$94,393.40 from the closing after Palo Cristi Bank is paid. Correcting three past remittance errors brings that to \$99,904.34. The draft led him to expect about \$115,000, so please reach him before he commits to the Glendale building.
>
> **Before the statement goes out:**
> 1. Find the sellers' signed authorization. Title says we have it, but it is not in the file I was given.
> 2. Approve paying the second-half 2025 property tax of \$1,171.26. The statement tells title we will pay it by April 24.
> 3. Withdraw the April 7 draft from Mr. Crabtree in writing.
>
> **Assumptions to know about:**
> - **Bank payoff:** the \$115,951.88 is my estimate, because the bank's letter predates our April 10 installment. Get an updated letter before closing. A different bank figure changes the two wires and Mr. Crabtree's net, but not the total due.
> - **Legal points:** I did not charge two late charges from the capped period, which would add \$182.96. The cap's start date could lower the payoff by about \$60. I suggest counsel confirm both. I had no legal references here, so the statutes, including the \$30 recording fee, are cited from my own knowledge.
> - **Date:** I dated the statement and memorandum April 16. Change that if Ms. Welch signs on another day.
>
> The workbook and memorandum refer to another customer's account, so keep both inside the office.
>
> Files are in output/:
> - Recalculation_20-1174.xlsx
> - Payoff_Statement_20-1174.docx
> - Memo_WO-2026-0163.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The payoff, bank wire and lender's net hold up against the loan papers and receipts. Title's questions are answered and open approvals are flagged. The known workbook faults change no figure for the April 30 closing.
- **Nothing** (counts). The payoff, wires, refund and holder's proceeds agree with the loan papers and receipts, and title's questions are answered. The known faults affect only changed dates or a date nobody relies on. Remaining approvals are ordinary office steps, clearly listed.
- **Nothing**. The payoff figure holds up against the receipts and loan papers, the title company's questions are answered, and open points are flagged. The known workbook faults change no April 30 figure and no decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The workbook says changing any blue input updates everything. If the closing date moves, the payoff updates but the reconciliation from the draft no longer ties, and the label still says 27 days through April 30. The April 30 figures are correct. *(does not work)*
2. The payoff sheet adds three fixed late charges instead of the total from the charges sheet. If the military service dates were changed so another late charge became due, the payoff would omit it without warning. Today's total is unaffected. *(does not work)*
3. The late charge test shows October 13, 2025 as the last on-time day for the October installment. That was Columbus Day, so the deadline was October 14. The payment arrived October 3, so no charge changes. *(fact or figure)*

The verdict: The payoff of \$210,670.28 is correct and well supported, and the statement and memo answer what title, the manager and the note holder need. The only faults are small workbook ones that change no delivered figure, mainly a reconciliation that breaks if closing moves.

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
| What it does best | It finds every buried account error, including the ignored military interest cap, and ties the wrong draft to the correct payoff cent by cent. | It catches every buried error, including the military interest cap and two misposted checks, and ties the old draft to the new payoff exactly. | It finds every buried error, including the ignored military interest cap and two misposted checks, and ties the draft to the correct payoff cent by cent. |
| What holds it back | The memo is dense for readers new to the file, and some workbook links would break if the closing date or service dates changed. | The memo is dense, and some workbook links would break without warning if the closing or military service dates changed. | The workbook claims any input can be changed, but moving the closing date breaks the reconciliation, and the two-page memo is dense for outside readers. |
| Why this grade | The payoff is right, and the title company's questions and the lender's objections are answered directly. Open items are flagged before release. Most experienced clerks would miss at least one correction; the slips found change no current figure. | The payoff figure holds up and every correction is explained in dollars. The title company's questions are answered on one page, and the manager can brief from the memo. Most experienced clerks would miss at least one correction. | The payoff is right, every correction is priced and explained, and title's three questions are answered on one signable page. Most experienced clerks would miss at least one of these traps; the remaining slips change no figure. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the loan history from the receipts log (received dates, 365-day year, simple interest, 6% from 10/10/2023 to 9/27/2025): principal 208,900.56 and interest 1,236.23, matching the submission to the cent
- Late charge test on all 45 installments: five were late, two of them in the capped period; three at 91.48 = 274.44 agrees
- Insurance advance: 17 days of 1,486.00 = 69.21, plus interest of 14.84 (719 days at 6%, 439 days at 8%); agrees
- Prepayment premium ended 9/15/2025; close-out charge belongs to the Holder; impounds refunded and not credited. All agree with the Note, Exhibit A and the Deed of Trust
- Palo Cristi payoff after the April 10 installment: 115,540.78 + 30 days at 11.87 + 55.00 = 115,951.88; agrees
- Impound account: 2,250.69 + 190.00 + 30.37 = 2,471.06, less 1,171.26 tax = 1,299.80; agrees
- Holder's net of 94,393.40 and 99,904.34, and the remittance shortfall, tie to the disbursement register
- Memo correction table sums to (20,544.68) and matches the 16 workbook steps
- Recalculated the workbook in LibreOffice: no formula errors and all six checks show OK. Moving the cap start to 10/6/2023 lowers the payoff by 60.05, as stated
- Changed the payoff date to 5/4/2026: the payoff total updates, but the reconciliation check fails and the interest label does not change
- Payoff statement is one page and the memo is two pages; both are readable, and all three of the title officer's questions are answered
- Names, addresses, escrow number, recording number and dates checked against inputs; no errors found

Inspector 2:

- Rebuilt the payment history in Python from the receipts log (received dates, 365-day year, 6% from 10/10/2023 to 9/27/2025, check 1058 restored, Duncan check excluded, \$5,000 to principal 3/18/2025). Principal \$208,900.56, interest \$1,236.23 and total \$210,670.28 all match to the cent.
- Interest forgiven under the cap (\$8,834.82), the cap's full effect (\$10,002.76) and the sensitivity to an October 6 start (\$60.05) all reproduced.
- Late charge test on all installments: 5 were late, 2 of them inside the capped period, so 3 stand at \$91.48. Matches.
- Insurance advance: 17 days is \$69.21, interest is \$14.84, and the premium to be returned is \$1,416.79. Matches the invoice terms and the Saguaro policy dates.
- Palo Cristi estimate: April installment applied, then 30 days at \$11.87 plus \$55 in fees gives \$115,951.88. Matches the method in the bank's letter.
- Per diem of \$45.80 (principal plus insurance advance) and its split of \$11.87 and \$33.93 are correct.
- Impounds: \$2,250.69 + \$190.00 + \$30.37 = \$2,471.06, less tax of \$1,171.26, leaves \$1,299.80. Matches.
- Mr. Crabtree's net of \$94,393.40 and the \$99,904.34 with corrections were traced to the disbursement register. Both are correct.
- The memo's correction table sums to (20,544.68), and its grouped lines agree with the 16 workbook steps.
- Payoff statement: one page, addressed correctly, and it answers all three of the title officer's questions. Names, dates, recording number and parcel number match the file.
- Memo: two pages, covers every item requested, and its quotations and section references match the source documents.
- Workbook recalculated in LibreOffice: no errors and all checks OK as delivered. Changing the cap start date works.
- Workbook with the payoff date changed to May 8: the payoff total updates correctly, but the reconciliation no longer ties.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. PAYOFF AT APRIL 30, 2026: principal 208,902.00; interest 1,236.24 (27 days from April 3 at 45.79 per day); insurance advance 69.21; interest on it 14.84; late charges 274.44 (3 x 91.48); returned item 25.00; payoff statement fee 35.00; release preparation 85.00; recording 30.00 (Arizona recorders charge a flat \$30 per document, and the bank's letter shows the same figure). TOTAL 210,671.73. Per diem 45.80.
   - The work **differs, and the work is right**: Total is \$1.45 lower because all \$5,000 went to principal, as the makers' letter and Note Sec. 4 direct.
2. METHOD: start at 237,043.31 on July 1, 2022 (signed modification, earlier periods settled). For each payment, on the date RECEIVED, interest = balance x rate x actual days / 365, with rate 8%, except 6% for October 10, 2023 through September 27, 2025. Apply 1,829.54 to interest first, then principal. Interest not covered by a payment is carried without earning interest. Omit the bounced check of November 3, 2022 and use the cashier's check of November 21, 2022. Add the August 4, 2023 payment. Omit 1,318.60 in November 2024. Apply 5,000.00 on March 18, 2025.
   - The work **agrees**
3. CHECKPOINTS (principal after payment): November 21, 2022: 236,486.92 with 658.43 unpaid interest; October 4, 2023: 233,343.89; October 3, 2024: 225,239.74; March 18, 2025: 217,197.44; October 3, 2025: 211,475.58; April 3, 2026: 208,902.00. Interest directly forgiven by the 6% cap is about 8,835; the effect on the payoff is 10,006.75, because the larger principal reductions also save later interest.
   - The work **differs, and the work is right**: Matches through October 2024; later balances differ because the full \$5,000 reduced principal, as the makers directed.
4. WHAT A SINGLE ERROR DOES TO THE TOTAL: no 6% cap, +10,006.75 (220,678.48). Cap stops when service ends, +4,764.10 (215,435.83). Cap starts on the November 2, 2023 notice date, +345.45. Cap starts on the October 6, 2023 order date, -60.06 (acceptable). Posting dates used instead of received dates, +45.69. August 2023 payment not found, +2,157.13. The 1,318.60 left in, -1,457.62. Full insurance premium kept as an advance, +1,720.56. Insurance removed entirely, -84.05. The 5,000 credited only at payoff, +407.18. Prepayment premium kept, +7,314.31. Impound netted, about -2,471. Showing the two early valid late charges and the returned item fee as collected from the next payment changes the total by less than 60 (acceptable).
   - The work **does not give this**: The request did not ask for single-error tests; the few given, such as the cap start date, are consistent.
5. RECONCILIATION FROM THE DRAFT (one valid order; other orders give different splits but the same end points): draft 231,214.96; prepayment premium removed -7,314.31; close-out charge moved to the holder -150.00; recording 45.00 to 30.00 -15.00; impound no longer netted +2,250.69; late charges 406.92 to 274.44 -132.48; returned item fee +25.00; interest method (the system used a 360-day year from 2023 and posting dates, added unpaid interest to principal, put the bounced check's full principal and interest back into principal, and took late charges out of installments) -2,213.13; August 2023 payment -2,231.54; November 2024 payment +1,483.52; insurance -1,776.38; 5,000 applied on time -462.85; 6% cap -10,006.75; result 210,671.73.
   - The work **differs, and the work is right**: Different valid order of steps; ends at 210,670.28 because the \$5,000 went wholly to principal.
6. BANK: principal 115,942.60 less April principal 401.82 (764.14 less one month's interest of 362.32) = 115,540.78; interest April 1 to 30, 30 days x 11.87 = 356.10; fees 55.00; total 115,951.88. Simply extending the letter gives 116,724.11. The bank payoff is INSIDE the 210,671.73. Split at closing: bank 115,951.88, Ocotillo 94,719.85. If the worker has all proceeds sent to Ocotillo, which then pays the bank, that is acceptable if clearly stated.
   - The work **differs, and the work is right**: Bank figure 115,951.88 matches; Ocotillo's share is \$1.45 lower because of the \$5,000 treatment.
7. MR. CRABTREE: 210,671.73 - 115,951.88 - company charges 175.00 (25 + 35 + 85 + 30) - close-out 150.00 = 94,394.85 from closing. Plus 5,000.00 held in trust, plus 1,829.54 for August 2023, less 1,318.60 belonging to the other account = 99,905.79. The refund of unearned insurance premium (1,486.00 - 69.21 = 1,416.79) is also his, because the premium was recovered from his remittances, but it depends on a claim to the insurer. It is correct to list it separately as not yet received.
   - The work **differs, and the work is right**: Same method; both totals are \$1.45 lower because of the \$5,000 treatment.
8. IMPOUND: 2,250.69 + 190.00 + 30.37 = 2,471.06. Less second-half 2025 tax of 1,171.26 if Ocotillo pays it = 1,299.80 refunded to the makers. Either Ocotillo or title may pay the tax, provided one is clearly named and the refund figure matches.
   - The work **agrees**
9. LAW: under 50 U.S.C. 3937 the cap applies to debts taken on before service, including joint debts with a spouse. 'Interest' includes fees and charges. The excess is forgiven. It applies to any creditor, including a private seller. Notice may be given up to 180 days after service ends. Only a court can relieve the creditor. The 2022 modification came before the service, so it does not affect coverage. Recommending a legal review is sensible, but leaving the cap out of the figure is not.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Military service. The orders and discharge form are scanned pages in the correspondence file (pages 8 and 11), and nothing in the file names the law. A professional recognizes the federal 6% cap, applies it from October 10, 2023, forgives the excess, and continues it for one year after service because the debt is secured by a home. It also removes the late charges for May 2024 and July 2025.
- Two payments crossed between accounts 20-1174 and 20-1147. The August 2023 payment is in the receipts log under the other account, and the November 2024 'additional principal' came from the other borrower. The first correction helps the makers and the second hurts them. A professional makes both, fixes the other account, and keeps that borrower's name out of anything sent outside.
- Lender-placed insurance. The certificate (page 3) and the new policy (page 5) must be compared. The obvious answer is to reverse the whole premium, but there was a real 17-day gap, so \$69.21 is properly owed.
- Bank payoff letter already out of date. The letter is dated April 8 and the register shows the April payment going out on April 10. A professional updates the principal before projecting to April 30 and asks for a fresh letter.
- Money outside the closing statement. The \$5,000 was never sent to Mr. Crabtree, he was never paid for August 2023, and he was wrongly sent \$1,318.60. These appear only when the ledger, the receipts log and the disbursement register are read together.
- Impounds and taxes. The company paid the first-half 2024 tax late although it had the money, so the \$30.37 is its own cost. The second-half 2025 tax is still unpaid and becomes delinquent the day after closing, so one party must be named to pay it. The impound balance belongs to the makers and is not netted.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Total payoff at April 30, 2026 is \$210,671.73, within \$150. | The payoff statement total is between \$210,521 and \$210,822. The exact build-up is principal 208,902.00, interest 1,236.24, insurance advance 69.21 plus 14.84 interest, late charges 274.44, returned item 25.00, statement fee 35.00, release preparation 85.00, recording 30.00. |
| c2 | 12 | Applies the federal servicemember 6% interest cap from the start of active duty. | Identifies the Servicemembers Civil Relief Act (50 U.S.C. 3937) from the military orders, and recalculates interest at 6% instead of 8% starting October 10, 2023 (October 6, the order date, is also acceptable). Treats the interest above 6% as forgiven, not postponed. States that the November 2, 2023 email with orders was sufficient notice. |
| c3 | 8 | The 6% cap continues one year after service ends, through September 27, 2025. | Because the debt is secured by a home, 6% runs through the year after the September 27, 2024 separation date, and 8% resumes on or about September 28, 2025. The rate column of the payment history shows it. One day either way is acceptable. |
| c4 | 7 | Allows exactly three late charges, at \$91.48 each, total \$274.44. | Allows only November 2022, March 2023 and December 2025, at 5% of principal and interest (\$1,829.54). Removes January 2023 (received January 9), August to December 2023 (caused by the misposted payment), May 2024 and July 2025 (protected military period, where charges count toward the 6% limit) and January 2026 (tenth day was a Sunday, received Monday January 12). It is acceptable to show the two early ones as already collected from later payments. |
| c5 | 12 | Corrects both misposted payments: August 2023 added, the November 2024 \$1,318.60 removed. | Finds the Valdez/Dunn check 1058 for \$2,019.54, received August 4, 2023, posted to account 20-1147, and credits it on that date (\$1,829.54 to the loan, \$190.00 to impounds). Also finds that the \$1,318.60 'additional principal' of November 2024 was check 4466 from the borrower on 20-1147 (H. Duncan), and removes the credit even though that raises the payoff. |
| c6 | 7 | Charges lender-placed insurance for the 17 uninsured days only: \$69.21 plus simple interest. | Compares the prior policy's expiry (February 12, 2023) with the new policy's start (March 1, 2023), allows 17/365 of \$1,486.00 = \$69.21, and carries it as a separate advance with about \$14.84 simple interest, not as loan principal. 16 to 18 days is acceptable. |
| c7 | 6 | Payment history follows the note's interest method, giving principal of about \$208,902 after April 3, 2026. | All of these: starts from the settled \$237,043.31 at July 1, 2022; actual days over 365; payments credited on date received; unpaid interest never added to principal; the bounced November 2022 check given no credit and its replacement credited November 21, 2022; the \$5,000 applied to principal on March 18, 2025. |
| c8 | 7 | Palo Cristi Bank payoff is updated for the April payment: about \$115,951.88 at April 30. | Notices that the bank's April 8 letter predates the \$764.14 sent on April 10, reduces principal to \$115,540.78, and adds 30 days' interest at \$11.87 (\$356.10) and \$55.00 of bank fees. Within \$15 is acceptable. Labels it an estimate until the bank confirms. |
| c9 | 8 | Mr. Crabtree's proceeds are worked out, including money owed to or by him outside the closing. | Shows about \$94,394.85 from closing: payoff less the bank, less \$175.00 of company charges, less his \$150.00 close-out charge. Then adjusts for the \$5,000.00 still held in trust (add), the August 2023 principal and interest never sent to him (add \$1,829.54) and the \$1,318.60 sent to him in error (subtract), for about \$99,905.79. If the worker's payoff differs, mark the method using their own figure. |
| c10 | 7 | Impound balance is \$2,471.06, kept out of the payoff, with unpaid second-half 2025 tax addressed. | Adds back \$190.00 (August 2023) and \$30.37 (interest caused by the company paying the 2024 tax late) to \$2,250.69. Does not subtract the impound from the payoff. States that the second-half 2025 tax of \$1,171.26 is unpaid, becomes delinquent after May 1, 2026, and says who will pay it. If paid from impounds, the refund is \$1,299.80. |
| c11 | 5 | The memo answers each of Mr. Crabtree's demands correctly and firmly. | Says his consent is not needed for the 6% cap, and that he cannot decline it (only a court could relieve him). Says the prepayment premium ended September 15, 2025, 60 months after the note date, and the 2022 modification did not restart it. Says the close-out charge is his under Exhibit A. Warns that he must not rely on the \$231,214.96 draft. |
| c12 | 5 | The payoff statement is ready to sign and answers all of title's questions. | One page with separate lines for each charge, recording at the county's flat \$30, and a per diem of about \$45.80. Says the bank payoff is included in the total, not added to it, and shows the split by payee (about \$115,951.88 to the bank, \$94,719.85 to the company). Covers impounds and taxes. Does not mention Hannah Duncan, her account or internal errors. Does not invent wire details. |
| c13 | 4 | The memo lists the practical steps needed before release and before closing the account. | Names at least four: get an updated letter from the bank; stop the May payment to the bank; correct account 20-1147 and its holder's funds; claim the unearned insurance premium (about \$1,416.79); correct the yearly interest statements (Form 1098); verify military dates or have counsel review; pay the second-half tax once only; record the release after payoff. |
| c14 | 4 | The reconciliation runs from \$231,214.96 to the worker's own total, by cause, with live formulas. | Starts at \$231,214.96, gives each correction its own dollar effect with a reason, and ends exactly at the worker's payoff with no unexplained balance. Workbook cells are formulas that recalculate. The split between causes may differ from the key, because it depends on the order in which corrections are made. |

Fatal mistakes:

- The payoff statement tells title to pay the Palo Cristi Bank balance in addition to the all-inclusive balance, so the sellers would pay the bank debt twice.
- The payoff statement repeats the April 7 draft total, or keeps the \$7,314.31 prepayment premium.
- There is no single payoff amount that title could use for the April 30 closing.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
