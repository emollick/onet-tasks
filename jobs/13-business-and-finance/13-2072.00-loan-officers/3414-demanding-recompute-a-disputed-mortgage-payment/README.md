# Recompute a disputed mortgage payment schedule

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Loan Officers](../README.md) › demanding assignment for O\*NET task 3414

> **O\*NET task:** Compute payment schedules.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebuild a disputed adjustable-rate mortgage's payment schedule from first installment to maturity, work out what the borrower is owed, and explain it. |
|:---|:---|
| Employer (invented) | Great Valley Loan Servicing, Inc., Knoxville, TN |
| To hand over | Excel workbook, two-page Word memo and one-page Word letter to the borrower |
| Time a person needs from scratch | **22 hours** (three estimates: 18, 22, 25) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Margaret Williamson, Vice President, Loan Servicing (m.williamson@greatvalleyservicing.com)  
> **To:** Nadia Coleman, Senior Loan Servicing Officer  
> **Cc:** Selam Pena, Compliance  
> **Date:** Monday, September 14, 2026  
> **Subject:** Ward, loan 0047-218863: recomputation of payment schedule
>
> Nadia,
>
> Mr. Josiah Ward has disputed his payment amounts in writing. His letter and the loan file are attached. I would like the payment schedule computed afresh from the loan documents and the law that applies to the loan, independently of the figures on LoanServ.
>
> Please prepare the following by Wednesday, September 23.
>
> 1. **An Excel workbook**, with working formulas, containing:
>    - the correct schedule for every installment from August 1, 2018 to July 1, 2048, showing rate, interest, principal, payment and balance. Please assume that all corrections are approved in time to post with the October 1, 2026 installment;
>    - a comparison of what we collected with what was due, installment by installment, through September 1, 2026, and the total to be returned to Mr. Ward or collected from him;
>    - a new escrow analysis for the twelve months beginning October 1, 2026, and the resulting total monthly payment.
>
> 2. **A memorandum to me, in Word, of no more than two pages.** It should give the corrected figures, explain where our figures departed from the correct ones and why, and state the basis for each decision you had to make. Please also state what must be done next and by when. I will share it with Selam and with Nicholas Porter at French Broad Savings Bank, which owns the loan, so it should stand on its own.
>
> 3. **A letter to Mr. Ward, in Word, of one page, for my signature.** It should tell him what he will pay and when, what remains to be paid, and what we are correcting, and it should answer the questions in his letter.
>
> For periods after the current rate year, follow the projection rule in Part 4 of the Servicing Manual. Escrow need not be projected beyond the twelve months.
>
> The October statement is on hold until I have your figures. Nothing has been sent to Mr. Ward other than the acknowledgment.
>
> Thank you for your attention to this.
>
> Margaret Williamson  
> Vice President, Loan Servicing  
> Great Valley Loan Servicing, Inc.  
> Knoxville, Tennessee

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_Adjustable\_Rate\_Note\_2018-06-14.pdf](inputs/01_Adjustable_Rate_Note_2018-06-14.pdf) · PDF, 8 KB
- [02\_Deed\_of\_Trust\_excerpt.pdf](inputs/02_Deed_of_Trust_excerpt.pdf) · PDF, 7 KB
- [03\_Loan\_master\_screens.txt](inputs/03_Loan_master_screens.txt) · text, 4 KB
- [04\_Payment\_history\_2018-2022\_Tellico.pdf](inputs/04_Payment_history_2018-2022_Tellico.pdf) · PDF, 13 KB
- [05\_Payment\_history\_2022-2026.csv](inputs/05_Payment_history_2022-2026.csv) · CSV table, 13 KB
- [06\_Military\_service\_packet.pdf](inputs/06_Military_service_packet.pdf) · PDF, 7 KB · marked "simulated" for this repository
- [07\_Disaster\_deferral\_agreement\_2024-11-14.pdf](inputs/07_Disaster_deferral_agreement_2024-11-14.pdf) · PDF, 4 KB
- [08\_Index\_table\_CMT1W.csv](inputs/08_Index_table_CMT1W.csv) · CSV table, 19 KB
- [09\_Servicing\_manual\_Part\_4\_extract.docx](inputs/09_Servicing_manual_Part_4_extract.docx) · Word document, 38 KB
- [10\_Comment\_log.txt](inputs/10_Comment_log.txt) · text, 8 KB
- [11\_Ward\_letter\_2026-08-20.pdf](inputs/11_Ward_letter_2026-08-20.pdf) · PDF, 3 KB
- [12\_Escrow\_file\_Ward.xlsx](inputs/12_Escrow_file_Ward.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Ward\_0047-218863\_Letter\_to\_Borrower.docx](output/Ward_0047-218863_Letter_to_Borrower.docx) · Word document, 38 KB
- [Ward\_0047-218863\_Memo\_to\_Williamson.docx](output/Ward_0047-218863_Memo_to_Williamson.docx) · Word document, 40 KB
- [Ward\_0047-218863\_Recomputation.xlsx](output/Ward_0047-218863_Recomputation.xlsx) · Excel workbook, 162 KB

Ward\_0047-218863\_Letter\_to\_Borrower.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Ward_0047-218863_Letter_to_Borrower.docx, page 1" width="300"></a>

Ward\_0047-218863\_Memo\_to\_Williamson.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Ward_0047-218863_Memo_to_Williamson.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Margaret,
>
> The Ward workbook, the two-page memo and the one-page letter are ready. Mr. Ward's payment from October 1, 2026 should be **\$1,553.34**, not \$1,706.44, and we owe him **\$4,870.26**. He asked in writing for principal rather than a check, so it posts to principal on October 1. He owes nothing for past installments.
>
> | | LoanServ | Correct |
> |---|---|---|
> | Interest rate | 6.625% | 6.500% |
> | Principal and interest | \$1,216.79 | \$1,176.28 |
> | Escrow | \$489.65 | \$377.06 |
> | Interest-bearing balance after the September installment | \$163,561.82 | \$164,423.22 |
> | Interest-bearing balance after the October installment and credit | – | \$159,267.31 |
> | Deferred balance | \$4,696.97 | \$4,220.41 |
>
> **What went wrong**
> - **Military 6% limit:** we started it late, calculated it the wrong way and ended it a year early.
> - **Index:** in 2024, 2025 and 2026 we used a figure that had not yet been released on the look-back date.
> - **Mortgage insurance:** it should have ended December 1, 2025.
> - **Late charges:** two were collected, and one assessed, while he was protected.
>
> **Dates**
> - **September 28:** approvals from you and French Broad. I set this date so the corrections can post on October 1.
> - **September 30:** cancel the mortgage insurance, so the October 10 premium is not paid.
> - **October 6:** last day for our written answer to Mr. Ward under Regulation X.
>
> **Before you sign the letter**
> - Fill in the mailing date and a contact telephone number. I found no number in the file.
> - Print the Schedule, Comparison and Escrow tabs of the workbook as its enclosures.
> - Send it only after the corrections are approved and the mortgage insurance is cancelled, because it says both are done.
>
> **For Selam**
> 1. Should the \$500.00 he sent in December 2024 have been applied to principal then? I followed the Manual and credited it now. The earlier date would be worth about \$262 more to him.
> 2. Are corrected rate-change notices needed for 2024 to 2026?
> 3. Please check the statute and regulation citations before the memo goes to Mr. Porter. I cited them without access to the published text.
>
> The index and mortgage insurance errors came from system settings, so other loans may have them too. The memo recommends a check.
>
> Figures after July 2027 assume the index stays at 3.70, as the Manual directs.
>
> Nadia
>
> Files are in output/:
> - Ward_0047-218863_Recomputation.xlsx
> - Ward_0047-218863_Memo_to_Williamson.docx
> - Ward_0047-218863_Letter_to_Borrower.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The new payment, refund, balances and escrow all follow from the loan papers. One sentence slightly misdescribes how \$193.57 gets back to Mr. Ward, but he receives every dollar. The mailing date and phone number are filled in at signing.
- **Nothing** (counts). The payment, refund, balances, escrow and deadlines agree with the loan papers and the manual. The one loose sentence, on how \$861.40 comes back, changes no figure or action. Mailing date and phone number are ordinary signing details.
- **Nothing**. The payment, refund, balances and escrow all hold up when recalculated from the loan papers. One sentence loosely explains where \$193.57 comes back, but no amount or action changes. Only the mailing date and phone number need filling in at signing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo, letter and workbook say the \$861.40 rise in the loan balance comes back to Mr. Ward inside the credit. Only \$667.83 does; the other \$193.57 comes back through the smaller storm deferral. The dollar totals are still right. *(reasoning or advice)*

The verdict: The corrected payment, refund, balances, escrow and deadlines are sound, and the judgment calls are explained openly. The one slip is a sentence that credits the whole \$861.40 balance change to the refund, when \$193.57 of it comes through the reduced storm deferral.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | better | about the same |
| What it does best | It finds every buried servicing error, including the military rate limit, unreleased index figures and mortgage insurance end date, and corrects them to the cent. | It catches every buried error (military rate cap, index release date, mortgage insurance end, deferral, cushion) and carries the corrected figures consistently through all three documents. | It finds every servicing error in the file, corrects each to the cent, and ties each decision to the note, statute or manual. |
| What holds it back | The memo and borrower letter are dense, and both slightly misstate how the \$861.40 balance increase comes back to Mr. Ward. | The letter and memo are dense, and they wrongly say the whole \$861.40 balance increase comes back through the credit. | The one-page letter and two-page memo are dense, and they slightly misstate how the \$861.40 balance increase comes back to Mr. Ward. |
| Why this grade | Payment, refund and balances are right, with each decision tied to law or contract. The borrower's questions are answered within the page limits. Most professionals would miss at least one trap; the one slip changes no dollar total. | The payment, refund and balances are right, with legal reasons and deadlines given. Most professionals would miss at least one of the hidden traps. The only confirmed slip is a small explanation that changes no total. | The payment, refund, escrow and balances are right despite several traps most officers would partly miss. The memo sets dated actions, the letter answers Mr. Ward's questions, and the only confirmed slip changes no dollar total. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 360 installments in separate code from the note, index release dates, 6% limit (April 2024 to June 2026 installments), 2022 prepayment and October 2026 credit: rates, P&I, balances (\$164,423.22 and \$159,267.31), last installment and \$298,800.04 / \$139,247.08 remaining totals all match
- Index at 45 days before each Change Date by release date: 4.75, 5.17, 4.05, 3.70, giving 6.125%, 7.875%, 6.750%, 6.500%. Matches
- Collected against due, installment by installment: \$3,196.51 over 26 installments with no shortfalls. Period subtotals match
- Deferred balance from four corrected installments: \$4,220.41. Matches
- Mortgage insurance: 78% of \$214,000 is \$166,920, first reached December 1, 2025 (balance \$166,860.22). Ten premiums total \$1,050.40. Matches
- Late charges: \$123.35 returned, \$62.25 reversed, November 2023 charge stands. Agrees with the history and Manual 4.5.4
- Escrow: \$4,379.45 a year, one-month cushion, \$1,459.85 required, \$145.29 short, \$377.06 a month, \$1,553.34 total. Matches
- \$500 treated as a January 1, 2025 prepayment: \$43.51 + \$8.53 + \$210.08, about \$262. Matches the memo
- Dates: 30 business days from August 24 is October 6 (Labor Day excluded); the 60-day credit-reporting, short-year escrow, MI notice and refund, and Form 1098 dates are all right
- Workbook recalculated in LibreOffice: no value changed and no errors. History rows from LoanServ and the Index tab match the source files
- Page images: memo is two pages, letter is one page, and the workbook pages viewed are readable
- Traced the \$861.40 balance difference by installment: \$667.83 comes from cash installments and \$193.57 from the deferred installments, so the stated explanation is not fully right

Inspector 2:

- Rebuilt all 360 installments independently in code from the note, index table, SCRA dates and deferral terms: interest, payment and balance match the Schedule tab on every line, with no mismatches.
- Index look-back: the figures released by May 17 are 4.75, 5.17, 4.05 and 3.70, giving 6.125%, 7.875%, 6.750% and 6.500%. These agree.
- SCRA 6% period and method (April 1, 2024 to June 1, 2026 installments, note payment less forgiven interest): agree. The deferred balance of \$4,220.41 agrees.
- Overcollection of \$3,196.51 P&I with no short installments, plus \$123.35 late charges, \$1,050.40 MI and \$500.00 unapplied, comes to \$4,870.26. Agrees.
- MI termination: the scheduled balance first falls to \$166,920 or below on December 1, 2025 (\$166,860.22). Agrees.
- Escrow: \$4,379.45 a year, one-month cushion, \$145.29 shortage, \$377.06 a month, total payment \$1,553.34. Agrees.
- Recalculated the workbook in LibreOffice: no cached value changed and all control checks read OK. The Index tab matches the source on all 453 rows.
- Dates: the 30-business-day deadline of October 6, the October 24 credit-reporting date, November 29, and the December 31 and January 15 MI dates are all right.
- The '\$262 more' figure for crediting the \$500 early was rebuilt (about \$43.50 P&I, \$8.53 balance and \$210.08 for two MI premiums). It holds.
- Letter figures and table checked against the schedule, and page limits checked: letter one page, memo two pages. All fine.
- Split the \$861.40 balance difference between cash installments and deferred installments: \$667.83 and \$193.57. The written explanation of it does not hold.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO USE THIS. P&I means principal and interest. 'Interest-bearing balance' is ordinary loan principal. 'Deferred balance' is the storm deferral, which bears no interest. An earlier mistake will change later numbers. For c7 to c10, judge later steps on the worker's own earlier figures where the wording allows, so one mistake is not charged twice.
   - The work **agrees**
2. 1. NOTE RATES. The index is the latest weekly figure released on or before May 17 (45 days before July 1). Week endings used: 5/12/2023 4.75; 5/10/2024 5.17; 5/9/2025 4.05; 5/8/2026 3.70. Add 2.75 and round to the nearest 0.125. 2023 gives 7.500, limited to 6.125 by the two-point limit. 2024 gives 7.92, so 7.875. 2025 gives 6.80, so 6.750. 2026 gives 6.45, so 6.500. In 2024, 2025 and 2026 the system used the week ending 5/17, 5/16 and 5/15, which had not been released by May 17. P&I: \$985.29; \$1,132.36 from 8/1/2023; \$1,320.64 from 8/1/2024; \$1,201.30 from 8/1/2025; \$1,176.28 from 8/1/2026. Everything through the March 1, 2024 installment agrees with the histories.
   - The work **agrees**
3. 2. MILITARY RELIEF. Orders received March 1, 2024, duty began March 4, 2024, released May 31, 2025, notice received October 8, 2024. Capped installments: April 1, 2024 to June 1, 2026 (27 installments). Payment = contract P&I less interest above 6%. Total forgiven is \$4,397.00, of which \$1,062.15 falls in the four deferred installments. Correct payments: 2024 Apr 1,114.48; May 1,114.50; Jun 1,114.53; Jul 1,114.56; Aug 1,054.00; Sep 1,054.32; Oct 1,054.62; Nov 1,054.95; Dec 1,055.26. 2025 Jan 1,055.58; Feb 1,055.92; Mar 1,056.24; Apr 1,056.57; May 1,056.89; Jun 1,057.23; Jul 1,057.57; Aug 1,096.21; Sep 1,096.36; Oct 1,096.53; Nov 1,096.69; Dec 1,096.85. 2026 Jan 1,097.01; Feb 1,097.18; Mar 1,097.35; Apr 1,097.51; May 1,097.67; Jun 1,097.84; Jul 1,201.30; Aug and Sep 1,176.28.
   - The work **agrees**
4. 3. OVERCOLLECTED P&I (cash installments only): Apr-Jul 2024 \$71.37; Aug-Sep 2024 \$560.82; Feb-May 2025 \$257.58; Jun-Jul 2025 \$554.34; Aug 2025-Jul 2026 \$1,671.38; Aug-Sep 2026 \$81.02. Total \$3,196.51.<br>Figures that show a particular mistake, all else right: relief ends with the June 1, 2025 installment, \$1,786.34; ends with May 1, 2025, \$1,522.93; starts with November 2024 but has the extra year, \$2,592.18; re-amortized at 6%, \$2,448.09; contract payment kept and the saving sent to principal, \$215.44; system's index weeks, \$3,231.82; deferred months wrongly counted as cash, \$3,673.07. With the index and everything else right but March 1, 2024 also capped, \$3,214.42.
   - The work **agrees**
5. 4. DEFERRED BALANCE. \$4,220.41, against the system's \$4,696.97.
   - The work **agrees**
6. 5. MORTGAGE INSURANCE. Original value is the lower of price \$214,000 and appraisal \$218,500. 78% is \$166,920. Scheduled balance is \$167,121.46 after 11/1/2025 and \$166,860.22 after 12/1/2025. The loan was current. Premiums cannot be required more than 30 days after that date, so January to September 2026 premiums are returned: \$945.36. Including the deferred balance in this test is wrong, because the law looks to the amortization schedule and not to the outstanding debt.
   - The work **differs, and the work is right**: Same end date. Returning December's premium as unearned is defensible, and the memo discloses the 30-day alternative and its \$105.04.
7. 6. TOTAL RETURNED. \$3,196.51 + \$123.35 + \$945.36 + \$500.00 = \$4,765.22. The unpaid \$62.25 late charge is reversed separately. Mr. Ward's letter asks for principal, not a check.
   - The work **differs, and the work is right**: \$4,870.26 is higher only by the December premium of \$105.04, a disclosed and defensible choice.
8. 7. BALANCE. Interest-bearing balance after 9/1/2026 is \$164,423.22. October 1, 2026: interest \$890.63, principal \$285.65, then credit \$4,765.22, leaving \$159,372.35. Subtracting the credit from the system's balance gives about \$158,796.60 before the October installment and is wrong.
   - The work **differs, and the work is right**: \$164,423.22 matches. \$159,267.31 is lower only by the \$105.04 December premium.
9. 8. FORWARD. \$1,176.28 through July 1, 2027, balance \$156,493.42. From August 1, 2027: \$1,139.84. Final installment July 1, 2048: \$1,139.94, plus deferred \$4,220.41. Remaining from October 2026: 262 installments totaling \$299,002.58, of which \$139,344.58 is interest, plus the deferred balance. All later payments assume the rate stays at 6.500%, as the manual requires.
   - The work **differs, and the work is right**: \$1,139.04 and \$298,800.04 follow correctly from the larger credit; the method is the same.
10. 9. ESCROW. Opening balance \$1,314.56. Items: county tax December \$1,471.18, city tax February \$694.27, homeowner's insurance June \$2,214.00. Base \$364.95. One-month cushion \$364.95. Required opening balance \$1,459.85. Shortage \$145.29, spread at \$12.11. Payment \$377.06. Total payment October 2026 to July 2027 is \$1,553.34, against \$1,706.44 billed in September. August and September 2027 would be \$1,516.90. Wrong variants: two-month cushion \$407.47; insurance left in \$490.85; both errors \$530.02.
   - The work **agrees**
11. 10. CHECK. P&I cash collected from August 2018 to September 2026, excluding the \$10,000 prepayment, is \$99,900.66. That equals correct interest plus correct principal on those installments plus \$3,196.51.
   - The work **agrees**
12. 11. RESPONSE DATE. Thirty business days after August 24, 2026, leaving out weekends and Labor Day, is October 6, 2026 (Regulation X, 12 CFR 1024.35).
   - The work **agrees**
13. ACCEPTABLE ALTERNATIVES. Prorating March 2024 interest from March 4 or from the order date changes the total by under \$3. A worker may flag for Compliance whether the insurer's refund should be handled separately from the principal credit, provided the amount is right. Citing the statutes by name is enough; section numbers are not required. A worker may also note that interest was overreported for tax in 2024 and 2025.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Military relief period (file 06 plus expert knowledge). The comment log and MIL1 screen show relief from the November 2024 installment, after the notice, to May 2025, and call the review closed. The Servicemembers Civil Relief Act (50 U.S.C. 3937) makes relief retroactive to the call to duty if notice and orders arrive within 180 days after release, and for a mortgage it continues one year after service. Because interest is paid in arrears (file 01), the capped installments are April 1, 2024 to June 1, 2026.
- Military payment method (expert knowledge against file 03). The system re-amortized the loan at 6%. The Act instead reduces each periodic payment by the interest forgiven for that period, so principal follows the note-rate schedule. In the first year of the 7.875% rate this is about \$65 a month lower than the payment the system charged.
- Late charges as interest (file 05 plus expert knowledge). The Act counts fees as interest, so late charges assessed while interest is already at 6% cannot stand. One earlier charge is valid and one later charge was never paid, so they need different treatment.
- Storm deferral (files 07, 05 and 06 together). The agreement defines the deferred amount as the P&I due, but Exhibit A lists the system's figures and the borrower acknowledges them and signs a release. Correcting the military relief changes the deferred balance. A general release inside another agreement is not an effective waiver of these rights.
- Mortgage insurance (files 02, 03 and the corrected schedule, plus expert knowledge). Nobody mentions it as a problem, and the log says no action until 2027. The Homeowners Protection Act ends borrower-paid insurance when the scheduled balance first reaches 78% of original value, and for adjustable loans uses the schedule then in effect. The 2023 reset already reflects the \$10,000 prepayment, so that date is December 1, 2025.
- Credit and balance (files 05, 07, 09 and 11 together). The system's principal balance is lower than the correct one because the borrower's excess payments partly went to principal. The credit must be taken from the corrected balance. Under the note, the prepayment does not change the monthly payment until after the next Change Date.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Note rates and contract principal-and-interest (P&I) payments are right for all four rate changes. | Index 4.75, 5.17, 4.05 and 3.70 for July 2023, 2024, 2025 and 2026, giving rates 6.125%, 7.875%, 6.750% and 6.500%. Contract P&I before any military relief: \$985.29 to July 2023, then \$1,132.36, \$1,320.64, \$1,201.30 and \$1,176.28 from each August 1. Allow \$0.05. |
| c2 | 11 | The 6% military interest cap covers the right installments: April 1, 2024 through June 1, 2026. | The cap runs from the call to active duty (March 2024), not from the October 2024 notice, and continues for one year after release on May 31, 2025 because the loan is a mortgage. Interest is paid in arrears, so the first reduced installment is April 1, 2024 and the last is June 1, 2026. July 1, 2026 returns to the full \$1,201.30. A day-count proration of March 2024 is acceptable. |
| c3 | 12 | Each capped payment equals the contract payment minus the forgiven interest, not a payment re-amortized at 6%. | Principal stays on the note-rate schedule and only interest above 6% comes off. Check: April 1, 2024 = \$1,114.48; August 1, 2024 = \$1,054.00; February 1, 2025 = \$1,055.92; August 1, 2025 = \$1,096.21; June 1, 2026 = \$1,097.84. Allow \$0.10. If the worker has different contract rates, test the method: payment = contract P&I less (note-rate interest less 6% interest). |
| c4 | 5 | Late charges are sorted correctly: one stands, two are returned, one is reversed. | November 2023 (\$56.62) stands because it predates service. May 2024 (\$56.62) and September 2024 (\$66.73) were paid during the protected period, when fees count as interest above the 6% cap, so \$123.35 is returned. March 2026 (\$62.25) was never paid, so it is reversed and not added to the money returned. |
| c5 | 8 | The storm-deferred balance is corrected to \$4,220.41, and the release in the deferral agreement is dealt with. | Deferred balance is the four reduced payments for October 2024 to January 2025: \$1,054.62 + \$1,054.95 + \$1,055.26 + \$1,055.58 = \$4,220.41, not \$4,696.97. The \$476.56 difference is not counted as cash collected. The memo says the borrower's acknowledgment and release in paragraph 8 does not defeat the military relief, with a sound reason (for example, a waiver of these rights needs its own separate document, or the agreement defines the balance as the amount due). |
| c6 | 12 | Mortgage insurance is ended by law at December 1, 2025, and later premiums are returned. | Finds that federal law ends this insurance automatically when the scheduled balance first reaches 78% of original value: 78% x \$214,000 (the lower of price and appraisal) = \$166,920. For an adjustable loan the schedule then in effect is used, not the original one. The balance reaches \$166,860.22 on December 1, 2025. The nine premiums for January to September 2026, 9 x \$105.04 = \$945.36, go back to Mr. Ward and the premium leaves future payments. One month either way is fine if it follows from the worker's own balances. |
| c7 | 7 | The total to be returned is \$4,765.22, built from four separate components. | Overcollected P&I \$3,196.51 + late charges \$123.35 + mortgage insurance \$945.36 + unapplied December 2024 money \$500.00 = \$4,765.22, supported by an installment-by-installment comparison. Allow \$5. |
| c8 | 7 | The credit is applied to the corrected balance, after the October 1, 2026 installment. | Corrected interest-bearing balance after September 1, 2026 is \$164,423.22, which is higher than the system's \$163,561.82. The October installment takes \$285.65 of principal, then the \$4,765.22 credit brings the balance to \$159,372.35. It goes to interest-bearing principal, not to the deferred balance and not by check. Judge the order and target on the worker's own figures if earlier errors changed the amounts. |
| c9 | 7 | The forward schedule holds, then resets, the payment correctly and pays the loan off on July 1, 2048. | P&I is \$1,176.28 from October 2026 through July 2027, despite the credit. It resets to \$1,139.84 on August 1, 2027, at 6.500%, over 252 installments. The last installment is \$1,139.94, and the deferred balance of \$4,220.41 is shown separately as due the same day. Allow small differences from the worker's own credit figure. |
| c10 | 7 | The new escrow payment is \$377.06 and the total monthly payment is \$1,553.34. | Annual items \$1,471.18 + \$694.27 + \$2,214.00 = \$4,379.45; monthly base \$364.95; cushion limited to one month (\$364.95) by section 3 of the deed of trust; low point in June 2027; required opening balance \$1,459.85 against \$1,314.56; shortage \$145.29, or \$12.11 a month. Escrow \$377.06 + P&I \$1,176.28 = \$1,553.34. Allow \$0.10. |
| c11 | 5 | The memo names the system's separate errors and gives the basis for each correction. | Explains at least five of these: index chosen by week-ending date, not release date; military relief started late, ended early and re-amortized; deferred balance included when payments were recalculated; deferral booked at wrong payments; late charges in the protected period; insurance date taken from the original schedule; two-month escrow cushion; \$500 left unapplied. Gives the document or law behind each, so an outsider can follow. |
| c12 | 4 | Next steps are specific and include the legal response date of October 6, 2026. | States that the written dispute received August 24, 2026 must be answered within 30 business days, which is October 6, 2026 (Labor Day excluded). Also names at least two real follow-ups with an owner: recover premiums from the insurer and end the coverage; correct the system's settings; correct interest reported for tax; settle interest with the bank; check other loans for the same errors. |
| c13 | 5 | The letter lets Mr. Ward, with no lending knowledge, see what he pays, when and why. | One page in plain language. States the October 1, 2026 total and its parts, when the payment is expected to change, the amount credited to principal at his request, the corrected deferred balance and its due date, and that the open late charge is removed. Makes clear that he owes nothing for the past and that later rates are estimates. Tone is direct and acknowledges the error. Figures agree with the workbook. |
| c14 | 2 | The workbook recalculates from inputs and proves its own totals. | Rates, dates and credits are inputs that drive live formulas through all 360 installments, and at least one check is shown, such as cash collected = interest + principal + overcollection, or ending balance = 0. |

Fatal mistakes:

- Treats interest above 6% during the protected period as still owed, by adding it to the balance, deferring it or billing it later. The law forgives it.
- Tells Mr. Ward that he owes money for past installments, or sends him a letter demanding it.
- There is no installment-by-installment schedule running to July 1, 2048.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
