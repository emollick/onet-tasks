# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AR\_memo\_2026-10-14.docx

[Open the file](output/AR_memo_2026-10-14.docx) · Word document, 39 KB

**Memo**

**To:** Deepa Ferguson, Controller

**From:** Yuki Mensah, Billing and Receivables

**Date:** October 14, 2026

**Subject:** Receivables at September 30: reconciled, with entries for your approval

**Both records should say \$678,728.43 at September 30.** Both were wrong. I found 20 errors, and once they are corrected the ledger and the aging agree. One of them, a \$412.50 ledger entry, I could not settle. Nothing has been posted or changed.

|                       | **Today**  | **Corrections** | **Corrected** |
|-----------------------|------------|-----------------|---------------|
| Ledger, account 1200  | 683,306.64 | (4,578.21)      | 678,728.43    |
| Billing system aging  | 680,156.64 | (1,428.21)      | 678,728.43    |
| Reserve, account 1290 | 30,807.44  | 21,447.90       | 52,255.34     |

Together the September entries lower profit by \$14,744.28, mostly through the reserve. None of them touches cash.

##### What went wrong

- **Conversion.** Five customer credits, \$9,846.40, were never loaded. GJ-0714 then raised the ledger and income by the same amount so the two would match. Five museum and college customers were also loaded with July 31 due dates on old invoices.

- **Payments and deposits in the wrong place.** Fairmile’s \$6,215.00 was entered twice. Corvane’s and Sandoval’s payments went to the wrong customers. Pacific Rim’s Phase 2 deposit was applied to Phase 1, and Hawthorne’s deposit was never moved out of 2300.

- **Month-end cutoff.** Two September invoices, \$21,571.74, went into the ledger in October. One October invoice and three October checks went into the September aging.

- **Ledger keying.** One credit memo was keyed backwards, one batch was \$360.00 short, and card fees were never recorded.

- **Halvorsen.** The write-off never reached the billing system. In the ledger it was charged to expense although the June reserve already covered it.

Igor’s note says to take off one of two Presidio Heights checks for \$3,150.00. **Please don’t.** They paid the July and August storage, and both are real. The match with the \$3,150.00 gap is a coincidence.

##### The reserve

The reserve needs \$30,497.90 more after Halvorsen is charged to it. The main reason is nine old museum and college invoices, \$49,145.00, at Aldergate, Eastmoor, Kearney, Pier Nine and Thornbury. The system showed them 61 days past due; they are 111 to 215 days. By the policy table they need \$23,879.50 of the total.

##### What I could not settle

- **GJ-0729, \$412.50.** It says “per D. Andrews, see email.” There is no email in the folder and no customer is named. Policy requires a document, so my figures reverse it. If Darnell supports it, the credit goes into the billing system instead and both records become \$678,315.93.

- **South Park, \$1,780.00.** The bank reversed their card payment of INV-10225 on September 16. I don’t know why, or how long we have to respond.

- **Old money we owe.** Quill & Anchor \$2,315.00, Silver Terrace \$684.50 and the Harrow & Vale deposit \$1,875.00. All date from 2023. We have no good address for the first, and the refund to the third came back.

- **Not checked.** There are no bank statements in the folder, so receipts are checked to the front desk log only. Seven job numbers are missing from Malia’s list; I will ask her whether any is unbilled work.

##### What you and Darnell need to decide or do

| **By**     | **Who**        | **What**                                                                                                                                                                                                                                                                                    |
|------------|----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Fri Oct 16 | Deepa          | Approve the 11 September entries and 2 October entries (tab 3), including \$918.81 of late charges to take off. GJ-0930-10 waits for Darnell’s answer below. Approve the billing changes (tab 4). I will make them as soon as you do.                                                       |
| Fri Oct 16 | Darnell        | Find the GJ-0729 email and name the customer. If he can’t, key GJ-0930-10.                                                                                                                                                                                                                  |
| Fri Oct 16 | Deepa          | Accept the policy rates for the five museum and college customers, or reserve any of them on its own. I have used the policy rates.                                                                                                                                                         |
| Fri Oct 16 | Deepa          | South Park: let me ask the processor for the reason and deadline now. Then choose to dispute it or collect from the customer.                                                                                                                                                               |
| Mon Oct 19 | Deepa          | Release October statements once the billing changes are in. Hold South Park’s, and send none to Halvorsen, Quill & Anchor or Silver Terrace. I would like to call Marchetti, Fairmile, Pacific Rim and the five museums and colleges first, because they will see older or larger balances. |
| Fri Oct 23 | Darnell, Deepa | Old money: try once more to find the owners. Refunds to Quill & Anchor and Harrow & Vale are over \$1,000, so they need Darnell. If we can’t find them, ask Jessica which belong on this year’s California unclaimed property report. I understand it is due before November 1.             |
| Fri Oct 30 | Deepa          | Nothing to decide, but the billing changes must be in before that day’s late-charge run, or it will charge the wrong customers again.                                                                                                                                                       |
| Mon Nov 2  | Deepa          | Third-quarter sales tax return (October 31 is a Saturday). Tax payable becomes \$25,620.21. That includes a \$362.25 claim for Halvorsen’s tax; please confirm it with Jessica before filing.                                                                                               |

Everything is in AR_reconciliation_2026-09-30.xlsx. Tab 8 has the old and new balances for the 18 customers that change.

## AR\_reconciliation\_2026-09-30.xlsx

[Open the file](output/AR_reconciliation_2026-09-30.xlsx) · Excel workbook, 72 KB

**Sheet: 1 Reconciliation**

| Accounts receivable: ledger 1200 and billing system aging, September 30, 2026 |   |   |   |   |
|---|---|---|---|---|
| From each record as it stands to the corrected balance. Error numbers refer to tab 2. Reductions are in brackets. |   |   |   |   |
| Error |   | Amount | Corrected by | Running balance |
| Ledger, account 1200 |   |   |   |   |
|   | Balance per trial balance, September 30 | 683307 |   | 683307 |
| 2 | Reverse GJ-0714, the conversion plug | -9846.4 | GJ-0930-01 | 673460 |
| 4 | Hawthorne deposit credited to INV-10379 | -9600 | GJ-0930-04; billing | 663860 |
| 11 | Late charges that should not have been added | -918.81 | GJ-0930-08; billing | 662941 |
| 12 | Credit memo CM-103 keyed backwards | -3476 | GJ-0930-02 | 659465 |
| 13 | Batch AR-0807 keyed 360.00 short | 360 | GJ-0930-03 | 659825 |
| 14 | Two September invoices keyed in October | 21571.7 | GJ-0930-05; GJ-1001-01 | 681397 |
| 17 | Card processing fees, July 14 to September 29 payouts | -691.24 | GJ-0930-06 | 680706 |
| 18 | Card charges of September 29 and 30 | -2390 | GJ-0930-07; GJ-1006-01 | 678316 |
|   | Ledger before GJ-0729 | 678316 |   | 678316 |
| 20 | Reverse GJ-0729, which has no document behind it (not settled; see note) | 412.5 | GJ-0930-10 (hold) | 678728 |
|   | Corrected ledger balance | 678728 |   | 678728 |
| Billing system aging |   |   |   |   |
|   | Total per aging, September 30 | 680157 |   | 680157 |
| 1 | Five credits left out at conversion | -9846.4 | Billing changes, tab 4 | 670310 |
| 5 | Pacific Rim deposit taken off the Phase 1 invoice | 7500 | Billing changes, tab 4 | 677810 |
| 8 | Fairmile payment entered twice | 6215 | Billing changes, tab 4 | 684025 |
| 9 | Halvorsen write-off not entered | -9412.25 | Billing changes, tab 4 | 674613 |
| 11 | Late charges that should not have been added | -918.81 | Billing changes, tab 4 | 673694 |
| 15 | Sutro Heights job not finished until October 6 | -5240 | Billing changes, tab 4 | 668454 |
| 16 | Three checks received October 1 | 8494.25 | Billing changes, tab 4 | 676948 |
| 19 | South Park card payment reversed by the bank | 1780 | Billing changes, tab 4 | 678728 |
| 3,4,6,7 | Wrong dates, or money on the wrong invoice or customer. No effect on the total | 0 | Billing changes, tab 4 | 678728 |
|   | Corrected aging total | 678728 |   | 678728 |
| Proof |   |   |   |   |
|   | Corrected ledger less corrected aging | 0 |   |   |
|   | Corrected aging per item listing (tab 6) less corrected aging above | 0 |   |   |
|   | Entries to 1200 (tab 3, September) less ledger corrections above | 0 |   |   |
|   | Billing changes (tab 4) less aging corrections above | 0 |   |   |
| Notes |   |   |   |   |
| GJ-0729. If Darnell supplies the email and it is a real credit, do not key GJ-0930-10. Enter a 412.50 credit memo for that customer in the billing system instead. Both records would then be 678,315.93, and the reserve would move slightly. |   |   |   |   |
| The 3,150.00 gap is not one item. The ledger corrections come to (4,578.21) and the aging corrections to (1,428.21); the difference happens to be 3,150.00. The two Presidio Heights checks of 3,150.00 (20418 and 20431) are separate payments of the July and August storage invoices. Neither should … |   |   |   |   |

**Sheet: 2 Errors**

| Every error found, July 1 to September 30, 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| The last two amount columns show what correcting the error does to each record. Brackets reduce receivables. |   |   |   |   |   |   |   |   |
| No. | Customer or batch | What happened | Document that shows it | Amount | Which record is wrong | Effect on ledger 1200 | Effect on aging | Corrected by |
| 1 | Conversion, 5 customers | Five customer credits were left out when open items were loaded on July 1: Buena Vista 3,475.00; Quill &amp; Anchor 2,315.00; Ingleside 2,131.90; Telegraph 1,240.00; Silver Terrace 684.50. | Old system aging 6/30/26 (205 items, 520,086.13) against the load file (200 items, 529,932.53) | 9846.4 | Aging | 0 | -9846.4 | Billing |
| 2 | GJ-0714 | The ledger was raised by the same 9,846.40 and credited to Miscellaneous Income so the two records would open equal. The ledger was right before this entry. | GJ-0714, 7/31/26; handover notes, "Conversion"; June 30 balance of 1200 equals the old aging | 9846.4 | Ledger | -9846.4 | 0 | GJ-0930-01 |
| 3 | 5 museum and college customers | All 15 of their June 30 invoices were loaded with invoice date July 1 and due date July 31. The 9 still open look 61 days past due; they are 111 to 215. Affects the aging columns and the reserve, not balances. | Old system aging, customers marked TERMS STMT, against the load file; AR policy section 2 (net 30 for all) | 49145 | Aging | 0 | 0 | Billing |
| 4 | Hawthorne Lane, J26-198 | The 9,600.00 deposit was due to be credited when INV-10379 was issued on 9/4. No DP batch was run, so the ledger still holds it in 2300. The billing system has the check sitting on account instead of on the invoice. | Estimate email 7/10/26; deposit register (credited 9/4/26); balance of 2300 is 9,600.00 over the register | 9600 | Both (aging: placement only) | -9600 | 0 | GJ-0930-04; billing |
| 5 | Pacific Rim, J26-203 | The 7,500.00 deposit for Phase 2 was applied to the Phase 1 invoice, INV-10142. All of INV-10142 is unpaid. | Accepted estimate E-2270, 7/20/26; deposit register; ledger batch CR-0722 holds it correctly in 2300 | 7500 | Aging | 0 | 7500 | Billing |
| 6 | Corvane Registrars | ACH of 8/6 for 12,640.00 was applied oldest-first to Corvane's own invoices. Corvane said it paid 26-0501 (Abernathy) 5,180.00, 26-0673 (Okafor-Lindh) 4,040.00 and INV-10115 3,420.00. So 9,220.00 is on the wrong customer. | Corvane email 8/5/26 | 9220 | Aging (wrong customer) | 0 | 0 | Billing |
| 7 | Sandoval / Marchetti | Bill.com ACH of 8/20 for 2,850.00 was put on Marchetti INV-10191. It was Sandoval's payment of 26-0741. | Sandoval email 9/18/26, confirmation P26081933; same number in the receipts log on 8/20/26 | 2850 | Aging (wrong customer) | 0 | 0 | Billing |
| 8 | Fairmile Collection | One ACH of 6,215.00 was entered twice: in CR-0819 as ACH 0819-4471, correctly, and in CR-0821 as "4471" against INV-10104 and INV-10248. | Receipts log has it once, 8/19/26. Ledger batch CR-0821 is 6,215.00 less than the billing batch | 6215 | Aging | 0 | 6215 | Billing |
| 9 | Halvorsen Project Space | The four invoices were written off in the ledger on 8/14 but not in the billing system. | Controller email 8/14/26; GJ-0721 | 9412.25 | Aging | 0 | -9412.25 | Billing |
| 10 | GJ-0721 (Halvorsen) | The write-off was charged to Bad Debt Expense. The June 30 reserve already covered 9,050.00 of it, so that cost is in the accounts twice. The other 362.25 is sales tax. No effect on 1200. | Reserve worksheet 6/30/26: "Reserved on its own, all but the sales tax"; 26-0367 is 4,200.00 plus 362.25 tax | 9412.25 | Ledger (6200, 1290, 2200) | 0 | 0 | GJ-0930-09 |
| 11 | Late charges, 6 customers | Late charges were added on invoices that were paid, written off or partly credited: Halvorsen 423.57; Abernathy 155.40; Okafor-Lindh 121.20; Ingleside 95.94 (part); Sandoval 85.50; Telegraph 37.20. | AR policy section 4, and the documents for errors 1, 6, 7 and 9. See tab 9 | 918.81 | Both | -918.81 | -918.81 | GJ-0930-08; billing |
| 12 | CM-0813, Richmond District | Credit memo CM-103 for 1,738.00 was keyed to the ledger backwards, as a charge. Correcting it takes twice the amount. | Billing batch CM-0813 against ledger journal CM-0813 | 3476 | Ledger | -3476 | 0 | GJ-0930-02 |
| 13 | AR-0807 | Invoice batch keyed to the ledger as 24,346.62. The batch is 24,706.62. Transport revenue was typed 20,485 for 20,845. | Billing batch AR-0807 against ledger journal AR-0807; job list prices agree with the batch | 360 | Ledger | 360 | 0 | GJ-0930-03 |
| 14 | AR-0930B | Two September jobs were keyed to the ledger on October 1: Grand View INV-10454 16,076.50 (finished 9/29) and Delancey Fischer INV-10455 5,495.24 (finished 9/30). | Job list J26-504 and J26-506; ledger journal AR-0930B dated 10/1/26 | 21571.7 | Ledger | 21571.7 | 0 | GJ-0930-05; GJ-1001-01 |
| 15 | Sutro Heights, INV-10456 | Billed in September for a job finished on October 6. It belongs to October, where the ledger has it. | Job list J26-507, finished 10/6/26; AR policy section 2 | 5240 | Aging | 0 | -5240 | Billing |
| 16 | CR-0930B | Three checks received on October 1 were entered as September 30: Garnet &amp; Lowe 2,925.00; Van Ness 2,824.25; Moraga 2,745.00. The ledger has them in October, which is right. | Receipts log 10/1/26 (postmarked 9/29); AR policy section 2 | 8494.25 | Aging | 0 | 8494.25 | Billing |
| 17 | Card payouts 7/14 to 9/29 | The ledger was credited with what the processor paid after its fees, so customers' payments are short by the fees. Includes a 25.00 chargeback fee. Nothing was charged to 6100 all quarter. | Card processor activity, fee column, 12 payouts; trial balance 6100 | 691.24 | Ledger | -691.24 | 0 | GJ-0930-06 |
| 18 | Card charges 9/29 and 9/30 | Anza Street 1,325.00 and Shotwell 1,065.00 were charged in September and paid out October 6. The ledger has them in October. | Card processor activity; AR policy section 2 (a card payment counts on the day charged) | 2390 | Ledger | -2390 | 0 | GJ-0930-07; GJ-1006-01 |
| 19 | South Park Poster House | The bank reversed the 1,780.00 card payment of INV-10225 on 9/16. The ledger has it through the 9/22 payout. The billing system still shows the invoice paid. | Card processor activity: chargeback 07E701 | 1780 | Aging | 0 | 1780 | Billing |
| 20 | GJ-0729 - NOT SETTLED | 412.50 taken off 1200 and transport revenue, "per D. Andrews, see email". There is no email in the folder, no customer is named, and the billing system has no matching credit. I have treated the ledger as wrong because policy requires a document. | GJ-0729, 8/31/26; AR policy section 6 | 412.5 | Ledger, unless Darnell supplies the email | 412.5 | 0 | GJ-0930-10 (hold) |
|   | Total |   |   |   |   | -4578.21 | -1428.21 |   |
|   | Note | Error 3 amount is the open balance carrying wrong dates. Errors 3, 4, 6 and 7 move nothing in the aging total but change what customers see. |   |   |   |   |   |   |

**Sheet: 3 Journal entries**

| Journal entries for approval |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Not posted. Entry numbers are suggested. Debits and credits are in the form to key. July and August are closed, so their corrections are dated September 30. |   |   |   |   |   |   |   |
| Entry | Date | Account | Account name | Debit | Credit | Why, and the document | Approved |
| GJ-0930-01 | 2026-09-30 | 4900 | Miscellaneous Income | 9846.4 |   | Reverse GJ-0714. The five credits are loaded in the billing system instead. Error 2; old system aging 6/30/26. |   |
| GJ-0930-01 | 2026-09-30 | 1200 | Accounts Receivable |   | 9846.4 |   |   |
| GJ-0930-02 | 2026-09-30 | 4100 | Crating Revenue (taxable) | 3200 |   | Correct CM-0813 (CM-103, Richmond District 1,738.00), keyed with debit and credit reversed. Twice the amount. Error 12. |   |
| GJ-0930-02 | 2026-09-30 | 2200 | Sales Tax Payable | 276 |   |   |   |
| GJ-0930-02 | 2026-09-30 | 1200 | Accounts Receivable |   | 3476 |   |   |
| GJ-0930-03 | 2026-09-30 | 1200 | Accounts Receivable | 360 |   | Correct AR-0807, keyed 24,346.62 for 24,706.62. Error 13. |   |
| GJ-0930-03 | 2026-09-30 | 4200 | Transport and Installation Revenue |   | 360 |   |   |
| GJ-0930-04 | 2026-09-30 | 2300 | Customer Deposits | 9600 |   | Credit the Hawthorne Lane deposit (CK 30417, J26-198) to INV-10379. Error 4; deposit register. |   |
| GJ-0930-04 | 2026-09-30 | 1200 | Accounts Receivable |   | 9600 |   |   |
| GJ-0930-05 | 2026-09-30 | 1200 | Accounts Receivable | 21571.7 |   | September part of AR-0930B: INV-10454 Grand View 16,076.50 and INV-10455 Delancey Fischer 5,495.24. Error 14; job list. Key GJ-1001-01 with it. |   |
| GJ-0930-05 | 2026-09-30 | 4100 | Crating Revenue (taxable) |   | 14800 |   |   |
| GJ-0930-05 | 2026-09-30 | 4200 | Transport and Installation Revenue |   | 5495.24 |   |   |
| GJ-0930-05 | 2026-09-30 | 2200 | Sales Tax Payable |   | 1276.5 |   |   |
| GJ-0930-06 | 2026-09-30 | 6100 | Card Processing Fees | 691.24 |   | Processor fees taken out of the 12 payouts from 7/14 to 9/29: July 202.23, August 238.13, September 250.88. Error 17. |   |
| GJ-0930-06 | 2026-09-30 | 1200 | Accounts Receivable |   | 691.24 |   |   |
| GJ-0930-07 | 2026-09-30 | 1050 | Card Settlements Receivable | 2320.08 |   | Cards charged 9/29 (Anza Street 1,325.00) and 9/30 (Shotwell 1,065.00), paid out 10/6. Error 18. Key GJ-1006-01 with it. |   |
| GJ-0930-07 | 2026-09-30 | 6100 | Card Processing Fees | 69.92 |   |   |   |
| GJ-0930-07 | 2026-09-30 | 1200 | Accounts Receivable |   | 2390 |   |   |
| GJ-0930-08 | 2026-09-30 | 4300 | Late Charges | 918.81 |   | Take off late charges: Halvorsen 423.57, Abernathy 155.40, Okafor-Lindh 121.20, Ingleside 95.94, Sandoval 85.50, Telegraph 37.20. Error 11; tab 9. |   |
| GJ-0930-08 | 2026-09-30 | 1200 | Accounts Receivable |   | 918.81 |   |   |
| GJ-0930-09 | 2026-09-30 | 1290 | Allowance for Doubtful Accounts | 9050 |   | Move the Halvorsen write-off (GJ-0721) to the reserve set aside for it, and its sales tax to 2200. Error 10; June 30 reserve worksheet. Confirm the tax claim with Jessica Jensen. |   |
| GJ-0930-09 | 2026-09-30 | 2200 | Sales Tax Payable | 362.25 |   |   |   |
| GJ-0930-09 | 2026-09-30 | 6200 | Bad Debt Expense |   | 9412.25 |   |   |
| GJ-0930-10 | 2026-09-30 | 1200 | Accounts Receivable | 412.5 |   | HOLD. Reverse GJ-0729. Key only if Darnell cannot supply the email and the customer by Friday, October 16. Error 20. |   |
| GJ-0930-10 | 2026-09-30 | 4200 | Transport and Installation Revenue |   | 412.5 |   |   |
| GJ-0930-11 | 2026-09-30 | 6200 | Bad Debt Expense | 30497.9 |   | Bring the reserve to the amount worked in tab 7. Key after GJ-0930-09. |   |
| GJ-0930-11 | 2026-09-30 | 1290 | Allowance for Doubtful Accounts |   | 30497.9 |   |   |
| September total |   |   |   | 89176.8 | 89176.8 |   |   |
| October entries. These go with GJ-0930-05 and GJ-0930-07, so October is not counted twice. |   |   |   |   |   |   |   |
| GJ-1001-01 | 2026-10-01 | 4100 | Crating Revenue (taxable) | 14800 |   | Take the two September invoices out of the AR-0930B journal of 10/1. Leaves INV-10456, 5,240.00, in October. Error 14. |   |
| GJ-1001-01 | 2026-10-01 | 4200 | Transport and Installation Revenue | 5495.24 |   |   |   |
| GJ-1001-01 | 2026-10-01 | 2200 | Sales Tax Payable | 1276.5 |   |   |   |
| GJ-1001-01 | 2026-10-01 | 1200 | Accounts Receivable |   | 21571.7 |   |   |
| GJ-1006-01 | 2026-10-06 | 1200 | Accounts Receivable | 2313.69 |   | Correct CC-1006, keyed as 2,523.69 to 1200. Clears the September cards from 1050 and leaves 210.00 (Candlestick, charged 10/2) as the October receipt. Error 18. |   |
| GJ-1006-01 | 2026-10-06 | 6100 | Card Processing Fees | 6.39 |   |   |   |
| GJ-1006-01 | 2026-10-06 | 1050 | Card Settlements Receivable |   | 2320.08 |   |   |
| October total |   |   |   | 23891.8 | 23891.8 |   |   |
| Accounts after the September entries. Credits in brackets. |   |   |   |   |   |   |   |
| Account |   |   | Account name | Trial balance 9/30 | Entries | Note | Corrected |
| 1050 |   |   | Card Settlements Receivable | 0 | 2320.08 | Cleared by the 10/6 payout | 2320.08 |
| 1200 |   |   | Accounts Receivable | 683307 | -4578.21 | Agrees with the corrected aging | 678728 |
| 1290 |   |   | Allowance for Doubtful Accounts | -30807.4 | -21447.9 | Agrees with tab 7 | -52255.3 |
| 2200 |   |   | Sales Tax Payable | -24982 | -638.25 | Third-quarter tax for the CDTFA return | -25620.2 |
| 2300 |   |   | Customer Deposits | -39125 | 9600 | Agrees with the deposit register, 29,525.00 | -29525 |
| 4100 |   |   | Crating Revenue (taxable) | -812255 | -11600 |   | -823855 |
| 4200 |   |   | Transport and Installation Revenue | -1,748,277.50 | -6267.74 |   | -1,754,545.24 |
| 4300 |   |   | Late Charges | -10855.8 | 918.81 |   | -9937.02 |
| 4900 |   |   | Miscellaneous Income | -10996.4 | 9846.4 |   | -1150 |
| 6100 |   |   | Card Processing Fees | 1402.77 | 761.16 |   | 2163.93 |
| 6200 |   |   | Bad Debt Expense | 23622.8 | 21085.7 |   | 44708.4 |
| Effect on profit for the year to date. Brackets reduce profit. |   |   |   |   | -14744.3 |   |   |

**Sheet: 4 Billing changes**

| Changes to make in the billing system, by customer and invoice |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Not made yet. Post in September, since July and August are closed, but keep the document date shown so that aging and late charges work. GJ-0729 may add one more credit; see tab 2, error 20. |   |   |   |   |   |   |   |   |   |   |
| Cust. no. | Customer | Invoice or document | Open now | Change | Open after | What to do | Document date | Post date | Document that supports it | Error |
| 1004 | Aldergate Museum of Design | 26-0356 | 7420 | 0 | 7420 | Change invoice date from 7/1/26 to 2/18/26 and due date from 7/31/26 to 3/20/26 | 2/18/26 | 9/30/26 | Old aging: 26-0356 due 3/20/26; load file has 7/31/26 | 3 |
| 1004 | Aldergate Museum of Design | 26-0375 | 3275 | 0 | 3275 | Change invoice date from 7/1/26 to 4/1/26 and due date from 7/31/26 to 5/1/26 | 4/1/26 | 9/30/26 | Old aging: 26-0375 due 5/1/26; load file has 7/31/26 | 3 |
| 1007 | Buena Vista Print Cabinet | CR 7719 | 0 | -3475 | -3475 | Enter credit on account. Do not apply it; hold for Jan-Mar 2027 | 5/19/26 | 9/30/26 | Old aging p.1: CR 7719, "hold for Jan-Mar 2027" | 1 |
| 1015 | Eastmoor University Art Collection | 26-0364 | 6185 | 0 | 6185 | Change invoice date from 7/1/26 to 3/12/26 and due date from 7/31/26 to 4/11/26 | 3/12/26 | 9/30/26 | Old aging: 26-0364 due 4/11/26; load file has 7/31/26 | 3 |
| 1015 | Eastmoor University Art Collection | 26-0397 | 4120 | 0 | 4120 | Change invoice date from 7/1/26 to 5/1/26 and due date from 7/31/26 to 5/31/26 | 5/1/26 | 9/30/26 | Old aging: 26-0397 due 5/31/26; load file has 7/31/26 | 3 |
| 1018 | Telegraph Contemporary | 26-0623 | 1240 | -1240 | 0 | Enter CR 5512 and apply it to 26-0623. Closes the invoice | 4/14/26 | 9/30/26 | Old aging p.2: CR 5512. Remittance 5588 of 7/13 takes this credit | 1 |
| 1018 | Telegraph Contemporary | LC-0033 | 18.6 | -18.6 | 0 | Take off the whole charge | 8/31/26 | 9/30/26 | 26-0623 was settled on 7/14 by CK 5588 plus credit CR 5512 | 11 |
| 1018 | Telegraph Contemporary | LC-0088 | 18.6 | -18.6 | 0 | Take off the whole charge | 9/30/26 | 9/30/26 | 26-0623 was settled on 7/14 by CK 5588 plus credit CR 5512 | 11 |
| 1022 | Fairmile Collection | INV-10104 | 0 | 4180 | 4180 | Delete duplicate receipt "4471" from batch CR-0821 | 8/21/26 | 9/30/26 | Receipts log has one Fairmile payment of 6,215.00: ACH 0819-4471 on 8/19 | 8 |
| 1022 | Fairmile Collection | INV-10248 | 1605 | 2035 | 3640 | Delete duplicate receipt "4471" from batch CR-0821 | 8/21/26 | 9/30/26 | As above | 8 |
| 1024 | Garnet &amp; Lowe Auctioneers | INV-10404 | 0 | 2925 | 2925 | Change receipt date of CK 8806 from 9/30/26 to 10/1/26 | 10/1/26 | Out 9/30/26, back in 10/1/26 | Receipts log: CK 8806 received 10/1/26 (postmarked 9/29) | 16 |
| 1026 | Hawthorne Lane Holdings | INV-10379 | 20856 | -9600 | 11256 | Apply the J26-198 deposit to this final invoice | 9/4/26 | 9/30/26 | Deposit register: credited 9/4/26 to INV-10379 | 4 |
| 1026 | Hawthorne Lane Holdings | On account | -9600 | 9600 | 0 | Take CK 30417 off account and re-enter it as a deposit applied | 9/4/26 | 9/30/26 | Estimate email 7/10/26; deposit register row for J26-198 | 4 |
| 1029 | Ingleside Cultural Center | 26-0388 | 5330 | -2131.9 | 3198.1 | Enter CR 26-C014 and apply it to 26-0388 | 4/28/26 | 9/30/26 | Old aging p.3: CM 26-C014 re 26-0388, second truck not used | 1 |
| 1029 | Ingleside Cultural Center | LC-0005 | 79.95 | -31.98 | 47.97 | Reduce to 47.97 (1.5% of 3,198.10) | 7/31/26 | 9/30/26 | Charged on 5,330.00; credit 26-C014 leaves 3,198.10 open | 11 |
| 1029 | Ingleside Cultural Center | LC-0035 | 79.95 | -31.98 | 47.97 | Reduce to 47.97 (1.5% of 3,198.10) | 8/31/26 | 9/30/26 | Charged on 5,330.00; credit 26-C014 leaves 3,198.10 open | 11 |
| 1029 | Ingleside Cultural Center | LC-0090 | 79.95 | -31.98 | 47.97 | Reduce to 47.97 (1.5% of 3,198.10) | 9/30/26 | 9/30/26 | Charged on 5,330.00; credit 26-C014 leaves 3,198.10 open | 11 |
| 1032 | Estate of Lionel Abernathy | 26-0501 | 5180 | -5180 | 0 | Apply 5,180.00 of ACH 0806-0636 | 8/6/26 | 9/30/26 | Corvane email 8/5/26 | 6 |
| 1032 | Estate of Lionel Abernathy | LC-0039 | 77.7 | -77.7 | 0 | Take off the whole charge | 8/31/26 | 9/30/26 | 26-0501 was paid 8/6. LC-0007 of 7/31 stays: it was 33 days past due then | 11 |
| 1032 | Estate of Lionel Abernathy | LC-0092 | 77.7 | -77.7 | 0 | Take off the whole charge | 9/30/26 | 9/30/26 | 26-0501 was paid 8/6. LC-0007 of 7/31 stays: it was 33 days past due then | 11 |
| 1033 | Kearney Institute for Asian Art | 26-0347 | 8930 | 0 | 8930 | Change invoice date from 7/1/26 to 1/28/26 and due date from 7/31/26 to 2/27/26 | 1/28/26 | 9/30/26 | Old aging: 26-0347 due 2/27/26; load file has 7/31/26 | 3 |
| 1033 | Kearney Institute for Asian Art | 26-0391 | 5215 | 0 | 5215 | Change invoice date from 7/1/26 to 4/15/26 and due date from 7/31/26 to 5/15/26 | 4/15/26 | 9/30/26 | Old aging: 26-0391 due 5/15/26; load file has 7/31/26 | 3 |
| 1039 | Marchetti Modern | INV-10191 | 0 | 2850 | 2850 | Unapply ACH 0820-7305. The invoice was never paid | 8/20/26 | 9/30/26 | Receipts log 8/20: Bill.com conf P26081933, which is Sandoval's | 7 |
| 1041 | Corvane Registrars | 26-0733 | 0 | 4865 | 4865 | Unapply ACH 0806-0636 | 8/6/26 | 9/30/26 | Corvane email 8/5/26: this payment was not for 26-0733 | 6 |
| 1041 | Corvane Registrars | INV-10116 | 0 | 2905 | 2905 | Unapply ACH 0806-0636 | 8/6/26 | 9/30/26 | Corvane email 8/5/26: this payment was not for INV-10116 | 6 |
| 1041 | Corvane Registrars | On account | -1450 | 1450 | 0 | Clear the on-account balance from ACH 0806-0636 | 8/6/26 | 9/30/26 | Corvane email 8/5/26 accounts for all 12,640.00 | 6 |
| 1044 | Halvorsen Project Space LLC | 26-0367 | 4562.25 | -4562.25 | 0 | Write off | 8/14/26 | 9/30/26 | Controller email 8/14/26, mail folder p.8 | 9 |
| 1044 | Halvorsen Project Space LLC | 26-0369 | 2980 | -2980 | 0 | Write off | 8/14/26 | 9/30/26 | Controller email 8/14/26, mail folder p.8 | 9 |
| 1044 | Halvorsen Project Space LLC | 26-0377 | 935 | -935 | 0 | Write off | 8/14/26 | 9/30/26 | Controller email 8/14/26, mail folder p.8 | 9 |
| 1044 | Halvorsen Project Space LLC | 26-0410 | 935 | -935 | 0 | Write off | 8/14/26 | 9/30/26 | Controller email 8/14/26, mail folder p.8 | 9 |
| 1044 | Halvorsen Project Space LLC | LC-0011 | 68.43 | -68.43 | 0 | Take off the whole charge | 7/31/26 | 9/30/26 | Controller email 8/14/26 | 11 |
| 1044 | Halvorsen Project Space LLC | LC-0012 | 44.7 | -44.7 | 0 | Take off the whole charge | 7/31/26 | 9/30/26 | Controller email 8/14/26 | 11 |
| 1044 | Halvorsen Project Space LLC | LC-0013 | 14.03 | -14.03 | 0 | Take off the whole charge | 7/31/26 | 9/30/26 | Controller email 8/14/26 | 11 |
| 1044 | Halvorsen Project Space LLC | LC-0014 | 14.03 | -14.03 | 0 | Take off the whole charge | 7/31/26 | 9/30/26 | Controller email 8/14/26 | 11 |
| 1044 | Halvorsen Project Space LLC | LC-0054 | 68.43 | -68.43 | 0 | Take off the whole charge | 8/31/26 | 9/30/26 | Controller email 8/14/26 | 11 |
| 1044 | Halvorsen Project Space LLC | LC-0055 | 44.7 | -44.7 | 0 | Take off the whole charge | 8/31/26 | 9/30/26 | Controller email 8/14/26 | 11 |
| 1044 | Halvorsen Project Space LLC | LC-0056 | 14.03 | -14.03 | 0 | Take off the whole charge | 8/31/26 | 9/30/26 | Controller email 8/14/26 | 11 |
| 1044 | Halvorsen Project Space LLC | LC-0057 | 14.03 | -14.03 | 0 | Take off the whole charge | 8/31/26 | 9/30/26 | Controller email 8/14/26 | 11 |
| 1044 | Halvorsen Project Space LLC | LC-0103 | 68.43 | -68.43 | 0 | Take off the whole charge | 9/30/26 | 9/30/26 | Controller email 8/14/26 | 11 |
| 1044 | Halvorsen Project Space LLC | LC-0104 | 44.7 | -44.7 | 0 | Take off the whole charge | 9/30/26 | 9/30/26 | Controller email 8/14/26 | 11 |
| 1044 | Halvorsen Project Space LLC | LC-0105 | 14.03 | -14.03 | 0 | Take off the whole charge | 9/30/26 | 9/30/26 | Controller email 8/14/26 | 11 |
| 1044 | Halvorsen Project Space LLC | LC-0106 | 14.03 | -14.03 | 0 | Take off the whole charge. Then switch late charges off for this customer | 9/30/26 | 9/30/26 | Controller email 8/14/26 | 11 |
| 1045 | Moraga Family Office | INV-10384 | 0 | 2745 | 2745 | Change receipt date of CK 3391 from 9/30/26 to 10/1/26 | 10/1/26 | Out 9/30/26, back in 10/1/26 | Receipts log: CK 3391 received 10/1/26 (postmarked 9/29) | 16 |
| 1047 | Okafor-Lindh Collection | 26-0673 | 4040 | -4040 | 0 | Apply 4,040.00 of ACH 0806-0636 | 8/6/26 | 9/30/26 | Corvane email 8/5/26 | 6 |
| 1047 | Okafor-Lindh Collection | LC-0058 | 60.6 | -60.6 | 0 | Take off the whole charge | 8/31/26 | 9/30/26 | 26-0673 was paid 8/6, before it was 31 days past due | 11 |
| 1047 | Okafor-Lindh Collection | LC-0107 | 60.6 | -60.6 | 0 | Take off the whole charge | 9/30/26 | 9/30/26 | 26-0673 was paid 8/6, before it was 31 days past due | 11 |
| 1049 | Pacific Rim Maritime Museum | INV-10142 | 3850 | 7500 | 11350 | Take CK 11862 off this invoice and out of receivables. It stays in 2300 for Phase 2 | 7/22/26 | 9/30/26 | Accepted estimate E-2270: deposit is credited against the Phase 2 invoice | 5 |
| 1052 | Pier Nine History Center | 26-0371 | 4675 | 0 | 4675 | Change invoice date from 7/1/26 to 3/25/26 and due date from 7/31/26 to 4/24/26 | 3/25/26 | 9/30/26 | Old aging: 26-0371 due 4/24/26; load file has 7/31/26 | 3 |
| 1053 | Quill &amp; Anchor Gallery | CR 1182 | 0 | -2315 | -2315 | Enter credit on account. Inactive customer, no refund yet | 2/17/23 | 9/30/26 | Old aging p.5; returned letter of 3/14/23, mail folder p.1 | 1 |
| 1058 | Sandoval Contemporary | 26-0741 | 2850 | -2850 | 0 | Apply ACH 0820-7305. Closes the invoice | 8/20/26 | 9/30/26 | Sandoval email 9/18/26, conf P26081933 | 7 |
| 1058 | Sandoval Contemporary | LC-0067 | 0 | -42.75 | -42.75 | Take off the whole charge. It has been paid, so 42.75 becomes an on-account credit | 8/31/26 | 9/30/26 | 26-0741 was paid 8/20. Sandoval email 9/18/26 asks for the credit | 11 |
| 1058 | Sandoval Contemporary | LC-0123 | 42.75 | -42.75 | 0 | Take off the whole charge | 9/30/26 | 9/30/26 | 26-0741 was paid 8/20 | 11 |
| 1061 | Silver Terrace Gallery | CR 2207 | 0 | -684.5 | -684.5 | Enter credit on account. Inactive customer, no refund yet | 9/8/23 | 9/30/26 | Old aging p.5 | 1 |
| 1063 | South Park Poster House | INV-10225 | 0 | 1780 | 1780 | Enter the chargeback of CARD 07E701. Reopens the invoice | 9/16/26 | 9/30/26 | Card processor activity: chargeback 9/16/26, payout 9/22/26 | 19 |
| 1064 | Sutro Heights Gallery | INV-10456 | 5240 | -5240 | 0 | Re-date invoice to 10/6/26, due 11/5/26, so that it falls in October | 10/6/26 | Out 9/30/26, back in 10/6/26 | Job list: J26-507 finished 10/6/26 | 15 |
| 1066 | Thornbury College Galleries | 26-0350 | 5860 | 0 | 5860 | Change invoice date from 7/1/26 to 2/5/26 and due date from 7/31/26 to 3/7/26 | 2/5/26 | 9/30/26 | Old aging: 26-0350 due 3/7/26; load file has 7/31/26 | 3 |
| 1066 | Thornbury College Galleries | 26-0428 | 3465 | 0 | 3465 | Change invoice date from 7/1/26 to 5/12/26 and due date from 7/31/26 to 6/11/26 | 5/12/26 | 9/30/26 | Old aging: 26-0428 due 6/11/26; load file has 7/31/26 | 3 |

… (2 more rows in the original file)

**Sheet: 5 Aging by customer**

| Corrected aging by customer, September 30, 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Built from the items in tab 6. The total agrees with the corrected ledger. |   |   |   |   |   |   |   |   |   |
| Cust. no. | Customer | Current | 1-30 | 31-60 | 61-90 | 91-120 | Over 120 | On account | Balance |
| 1001 | Alamo Row Gallery | 9805 | 0 | 0 | 0 | 0 | 0 | 0 | 9805 |
| 1002 | Anza Street Editions | 285 | 1725 | 0 | 0 | 0 | 0 | 0 | 2010 |
| 1003 | Arroyo &amp; Finch Interiors | 2504.96 | 0 | 0 | 0 | 0 | 1665 | 0 | 4169.96 |
| 1004 | Aldergate Museum of Design | 12550.5 | 0 | 0 | 0 | 0 | 10695 | 0 | 23245.5 |
| 1005 | Bayview Print Workshop | 340 | 0 | 0 | 0 | 0 | 0 | 0 | 340 |
| 1006 | Belcourt Family Trust | 6676.41 | 6501.21 | 0 | 0 | 0 | 0 | 0 | 13177.6 |
| 1007 | Buena Vista Print Cabinet | 0 | 0 | 0 | 0 | 0 | 0 | -3475 | -3475 |
| 1008 | Calloway Textile Archive | 2115 | 3421.69 | 0 | 0 | 0 | 0 | 0 | 5536.69 |
| 1009 | Candlestick Studio Collective | 2735.54 | 0 | 0 | 0 | 0 | 0 | 0 | 2735.54 |
| 1010 | Castellan Advisory | 7703.38 | 2460 | 5703.75 | 0 | 0 | 3960 | 0 | 19827.1 |
| 1012 | Delancey Fischer LLP | 7130.05 | 0 | 0 | 0 | 0 | 0 | 0 | 7130.05 |
| 1013 | Dogwood &amp; Pell Framing | 2192.41 | 325.88 | 0 | 0 | 0 | 0 | 0 | 2518.29 |
| 1014 | Dolores Park Arts Council | 4905 | 4050 | 0 | 0 | 0 | 0 | 0 | 8955 |
| 1015 | Eastmoor University Art Collection | 4429.16 | 12870 | 0 | 0 | 0 | 10305 | 0 | 27604.2 |
| 1016 | Elkhorn Ceramics | 5553.49 | 1120 | 8795.98 | 0 | 0 | 0 | 0 | 15469.5 |
| 1017 | Esplanade Hotel Collection | 10219.8 | 3420 | 0 | 0 | 0 | 0 | 0 | 13639.8 |
| 1018 | Telegraph Contemporary | 895 | 0 | 0 | 0 | 0 | 0 | 0 | 895 |
| 1019 | Farallon Photo Archive | 4627.43 | 6615 | 0 | 0 | 0 | 0 | 0 | 11242.4 |
| 1020 | Fell Street Projects | 9940 | 2030 | 0 | 0 | 0 | 0 | 0 | 11970 |
| 1021 | Fenwick Estate | 4550 | 0 | 0 | 0 | 0 | 0 | 0 | 4550 |
| 1022 | Fairmile Collection | 0 | 3640 | 4180 | 0 | 0 | 0 | 0 | 7820 |
| 1023 | Galindo Sculpture Studio | 18352.4 | 0 | 0 | 0 | 0 | 2745 | 0 | 21097.4 |
| 1024 | Garnet &amp; Lowe Auctioneers | 7965 | 1035 | 0 | 0 | 0 | 0 | 0 | 9000 |
| 1025 | Grand View Decorative Arts | 23511.5 | 0 | 0 | 0 | 0 | 0 | 0 | 23511.5 |
| 1026 | Hawthorne Lane Holdings | 11256 | 0 | 0 | 0 | 0 | 0 | 0 | 11256 |
| 1027 | Hayes &amp; Ibarra Fine Prints | 7095 | 0 | 0 | 0 | 0 | 0 | 0 | 7095 |
| 1028 | Hearthstone Conservation | 7626.41 | 0 | 0 | 0 | 0 | 0 | 0 | 7626.41 |
| 1029 | Ingleside Cultural Center | 95.94 | 0 | 47.97 | 0 | 0 | 3198.1 | 0 | 3342.01 |
| 1030 | Jessup Rare Books | 465 | 0 | 0 | 0 | 0 | 0 | 0 | 465 |
| 1031 | Juniper Serra Gallery | 5006.7 | 5523.58 | 28.35 | 0 | 0 | 1890 | 0 | 12448.6 |
| 1032 | Estate of Lionel Abernathy | 0 | 0 | 77.7 | 0 | 0 | 0 | 0 | 77.7 |
| 1033 | Kearney Institute for Asian Art | 13607.6 | 0 | 0 | 3275 | 0 | 14145 | 0 | 31027.6 |
| 1034 | Kingfisher Biotech (Corporate Art) | 6097.07 | 10395 | 3220 | 0 | 0 | 0 | 0 | 19712.1 |
| 1035 | Lakeside Quilt Museum | 3220 | 0 | 0 | 0 | 0 | 0 | 0 | 3220 |
| 1036 | Presidio Heights Collections Trust | 3150 | 0 | 0 | 0 | 0 | 0 | 0 | 3150 |
| 1038 | Lombard Ceramics Guild | 1013.66 | 895 | 13.43 | 3955 | 0 | 0 | 0 | 5877.09 |
| 1039 | Marchetti Modern | 2850 | 2850 | 0 | 0 | 0 | 0 | 0 | 5700 |
| 1040 | Mariposa Glassworks | 17241.2 | 8303.33 | 1647.52 | 7134.56 | 0 | 0 | 0 | 34326.7 |
| 1041 | Corvane Registrars | 0 | 0 | 2905 | 4865 | 0 | 0 | 0 | 7770 |
| 1042 | Minna Street Media Arts | 974.4 | 960 | 0 | 0 | 0 | 0 | 0 | 1934.4 |
| 1043 | Mission Creek Murals | 14474.5 | 5295 | 0 | 2460 | 0 | 0 | 0 | 22229.5 |
| 1045 | Moraga Family Office | 11160 | 2790 | 0 | 0 | 0 | 0 | 0 | 13950 |
| 1048 | Outer Sunset Surf Museum | 6584.01 | 540 | 12145.4 | 6570 | 0 | 1125 | 0 | 26964.4 |
| 1049 | Pacific Rim Maritime Museum | 57.75 | 0 | 11350 | 0 | 0 | 0 | 0 | 11407.8 |
| 1050 | Parnassus Medical Art Program | 14685 | 0 | 0 | 0 | 0 | 0 | 0 | 14685 |
| 1051 | Pelham &amp; Roe Consultants | 6791.57 | 0 | 980 | 0 | 0 | 0 | 0 | 7771.57 |
| 1052 | Pier Nine History Center | 10894.5 | 7425 | 0 | 0 | 0 | 4675 | 0 | 22994.5 |
| 1053 | Quill &amp; Anchor Gallery | 0 | 0 | 0 | 0 | 0 | 0 | -2315 | -2315 |
| 1054 | Potrero Works on Paper | 66.15 | 0 | 0 | 0 | 0 | 4410 | 0 | 4476.15 |
| 1055 | Redstone Capital Partners | 0 | 10386.1 | 0 | 0 | 0 | 0 | 0 | 10386.1 |
| 1056 | Richmond District Arts Fund | 4016.76 | 9171.28 | 8483.93 | 3150 | 0 | 0 | 0 | 24822 |
| 1057 | Rincon Plaza Lobby Arts | 4521.51 | 0 | 109.98 | 0 | 7332.19 | 0 | 0 | 11963.7 |
| 1058 | Sandoval Contemporary | 0 | 0 | 0 | 0 | 0 | 0 | -42.75 | -42.75 |
| 1059 | Seacliff Residence Trust | 1272.78 | 2410 | 0 | 0 | 0 | 0 | 0 | 3682.78 |
| 1060 | Shotwell Iron Studio | 935 | 1827.63 | 0 | 0 | 0 | 0 | 0 | 2762.63 |
| 1061 | Silver Terrace Gallery | 0 | 0 | 0 | 0 | 0 | 0 | -684.5 | -684.5 |
| 1062 | Sorrel Street Studio | 1135 | 624.59 | 0 | 0 | 0 | 0 | 0 | 1759.59 |

… (13 more rows in the original file)

**Sheet: 6 Aging detail**

| Corrected aging by customer and invoice, September 30, 2026 |   |   |   |   |   |   |   |   | As of | 2026-09-30 |
|---|---|---|---|---|---|---|---|---|---|---|
| By due date. Credits have no due date and are shown as on account. The last column gives the error number where an item changed. |   |   |   |   |   |   |   |   |   |   |
| Cust. no. | Customer | Document | Invoice date | Due date | Days past due | Open amount | Column | Error |   |   |
| 1001 | Alamo Row Gallery | INV-10306 | 2026-09-01 | 2026-10-01 | 0 | 2460 | Current |   |   |   |
| 1001 | Alamo Row Gallery | INV-10385 | 2026-09-11 | 2026-10-11 | 0 | 4545 | Current |   |   |   |
| 1001 | Alamo Row Gallery | INV-10441 | 2026-09-29 | 2026-10-29 | 0 | 2800 | Current |   |   |   |
| 1002 | Anza Street Editions | INV-10256 | 2026-08-18 | 2026-09-17 | 13 | 1025 | 1-30 |   |   |   |
| 1002 | Anza Street Editions | INV-10284 | 2026-08-25 | 2026-09-24 | 6 | 700 | 1-30 |   |   |   |
| 1002 | Anza Street Editions | INV-10307 | 2026-09-01 | 2026-10-01 | 0 | 285 | Current |   |   |   |
| 1003 | Arroyo &amp; Finch Interiors | 26-0394 | 2026-04-21 | 2026-05-21 | 132 | 1665 | Over 120 |   |   |   |
| 1003 | Arroyo &amp; Finch Interiors | LC-0024 | 2026-08-31 | 2026-09-30 | 0 | 24.98 | Current |   |   |   |
| 1003 | Arroyo &amp; Finch Interiors | INV-10308 | 2026-09-01 | 2026-10-01 | 0 | 1240 | Current |   |   |   |
| 1003 | Arroyo &amp; Finch Interiors | INV-10442 | 2026-09-29 | 2026-10-29 | 0 | 1215 | Current |   |   |   |
| 1003 | Arroyo &amp; Finch Interiors | LC-0079 | 2026-09-30 | 2026-10-30 | 0 | 24.98 | Current |   |   |   |
| 1004 | Aldergate Museum of Design | 26-0356 | 2026-02-18 | 2026-03-20 | 194 | 7420 | Over 120 | 3 |   |   |
| 1004 | Aldergate Museum of Design | 26-0375 | 2026-04-01 | 2026-05-01 | 152 | 3275 | Over 120 | 3 |   |   |
| 1004 | Aldergate Museum of Design | LC-0025 | 2026-08-31 | 2026-09-30 | 0 | 111.3 | Current |   |   |   |
| 1004 | Aldergate Museum of Design | LC-0026 | 2026-08-31 | 2026-09-30 | 0 | 49.13 | Current |   |   |   |
| 1004 | Aldergate Museum of Design | INV-10309 | 2026-09-01 | 2026-10-01 | 0 | 3275 | Current |   |   |   |
| 1004 | Aldergate Museum of Design | INV-10371 | 2026-09-04 | 2026-10-04 | 0 | 2745 | Current |   |   |   |
| 1004 | Aldergate Museum of Design | INV-10386 | 2026-09-11 | 2026-10-11 | 0 | 3269.61 | Current |   |   |   |
| 1004 | Aldergate Museum of Design | INV-10443 | 2026-09-29 | 2026-10-29 | 0 | 2940 | Current |   |   |   |
| 1004 | Aldergate Museum of Design | LC-0080 | 2026-09-30 | 2026-10-30 | 0 | 111.3 | Current |   |   |   |
| 1004 | Aldergate Museum of Design | LC-0081 | 2026-09-30 | 2026-10-30 | 0 | 49.13 | Current |   |   |   |
| 1005 | Bayview Print Workshop | INV-10310 | 2026-09-01 | 2026-10-01 | 0 | 340 | Current |   |   |   |
| 1006 | Belcourt Family Trust | INV-10272 | 2026-08-21 | 2026-09-20 | 10 | 3763.86 | 1-30 |   |   |   |
| 1006 | Belcourt Family Trust | INV-10292 | 2026-08-28 | 2026-09-27 | 3 | 2737.35 | 1-30 |   |   |   |
| 1006 | Belcourt Family Trust | INV-10416 | 2026-09-22 | 2026-10-22 | 0 | 2851.41 | Current |   |   |   |
| 1006 | Belcourt Family Trust | INV-10444 | 2026-09-29 | 2026-10-29 | 0 | 3825 | Current |   |   |   |
| 1007 | Buena Vista Print Cabinet | CR 7719 | 2026-05-19 |   |   | -3475 | On account | 1 |   |   |
| 1008 | Calloway Textile Archive | INV-10293 | 2026-08-28 | 2026-09-27 | 3 | 3421.69 | 1-30 |   |   |   |
| 1008 | Calloway Textile Archive | INV-10417 | 2026-09-22 | 2026-10-22 | 0 | 2115 | Current |   |   |   |
| 1009 | Candlestick Studio Collective | INV-10313 | 2026-09-01 | 2026-10-01 | 0 | 210 | Current |   |   |   |
| 1009 | Candlestick Studio Collective | INV-10394 | 2026-09-15 | 2026-10-15 | 0 | 1194.88 | Current |   |   |   |
| 1009 | Candlestick Studio Collective | INV-10432 | 2026-09-25 | 2026-10-25 | 0 | 1004.78 | Current |   |   |   |
| 1009 | Candlestick Studio Collective | INV-10445 | 2026-09-29 | 2026-10-29 | 0 | 325.88 | Current |   |   |   |
| 1010 | Castellan Advisory | 26-0345 | 2026-01-20 | 2026-02-19 | 223 | 3960 | Over 120 |   |   |   |
| 1010 | Castellan Advisory | INV-10121 | 2026-07-24 | 2026-08-23 | 38 | 5670 | 31-60 |   |   |   |
| 1010 | Castellan Advisory | LC-0003 | 2026-07-31 | 2026-08-30 | 31 | 33.75 | 31-60 |   |   |   |
| 1010 | Castellan Advisory | INV-10166 | 2026-08-01 | 2026-08-31 | 30 | 2460 | 1-30 |   |   |   |
| 1010 | Castellan Advisory | LC-0027 | 2026-08-31 | 2026-09-30 | 0 | 59.4 | Current |   |   |   |
| 1010 | Castellan Advisory | LC-0029 | 2026-08-31 | 2026-09-30 | 0 | 36.9 | Current |   |   |   |
| 1010 | Castellan Advisory | INV-10314 | 2026-09-01 | 2026-10-01 | 0 | 2460 | Current |   |   |   |
| 1010 | Castellan Advisory | INV-10372 | 2026-09-04 | 2026-10-04 | 0 | 3010 | Current |   |   |   |
| 1010 | Castellan Advisory | INV-10380 | 2026-09-08 | 2026-10-08 | 0 | 1015 | Current |   |   |   |
| 1010 | Castellan Advisory | INV-10418 | 2026-09-22 | 2026-10-22 | 0 | 977.63 | Current |   |   |   |
| 1010 | Castellan Advisory | LC-0082 | 2026-09-30 | 2026-10-30 | 0 | 59.4 | Current |   |   |   |
| 1010 | Castellan Advisory | LC-0083 | 2026-09-30 | 2026-10-30 | 0 | 85.05 | Current |   |   |   |
| 1012 | Delancey Fischer LLP | INV-10419 | 2026-09-22 | 2026-10-22 | 0 | 1634.81 | Current |   |   |   |
| 1012 | Delancey Fischer LLP | INV-10455 | 2026-09-30 | 2026-10-30 | 0 | 5495.24 | Current |   |   |   |
| 1013 | Dogwood &amp; Pell Framing | INV-10250 | 2026-08-14 | 2026-09-13 | 17 | 325.88 | 1-30 |   |   |   |
| 1013 | Dogwood &amp; Pell Framing | INV-10317 | 2026-09-01 | 2026-10-01 | 0 | 210 | Current |   |   |   |
| 1013 | Dogwood &amp; Pell Framing | INV-10364 | 2026-09-01 | 2026-10-01 | 0 | 977.63 | Current |   |   |   |
| 1013 | Dogwood &amp; Pell Framing | INV-10374 | 2026-09-04 | 2026-10-04 | 0 | 1004.78 | Current |   |   |   |
| 1014 | Dolores Park Arts Council | INV-10236 | 2026-08-11 | 2026-09-10 | 20 | 4050 | 1-30 |   |   |   |
| 1014 | Dolores Park Arts Council | INV-10318 | 2026-09-01 | 2026-10-01 | 0 | 2175 | Current |   |   |   |
| 1014 | Dolores Park Arts Council | INV-10381 | 2026-09-08 | 2026-10-08 | 0 | 2730 | Current |   |   |   |
| 1015 | Eastmoor University Art Collection | 26-0364 | 2026-03-12 | 2026-04-11 | 172 | 6185 | Over 120 | 3 |   |   |
| 1015 | Eastmoor University Art Collection | 26-0397 | 2026-05-01 | 2026-05-31 | 122 | 4120 | Over 120 | 3 |   |   |
| 1015 | Eastmoor University Art Collection | INV-10237 | 2026-08-11 | 2026-09-10 | 20 | 5445 | 1-30 |   |   |   |

… (271 more rows in the original file)

**Sheet: 7 Reserve 1290**

| Reserve for doubtful accounts, 1290, September 30, 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| AR policy section 5. Every open invoice and late charge in the corrected aging. Credits on account are not netted. |   |   |   |   |   |
| Days past due | Open invoices, corrected | Rate | Reserve | Aging as run | Reserve on aging as run |
| Not yet due | 359437 | 0.005 | 1797.19 | 369028 | 1845.14 |
| 1-30 | 141348 | 0.02 | 2826.95 | 131858 | 2637.17 |
| 31-60 | 70976 | 0.06 | 4258.56 | 56423 | 3385.38 |
| 61-90 | 32029.6 | 0.15 | 4804.43 | 84439.6 | 12665.9 |
| 91-120 | 10797.2 | 0.3 | 3239.16 | 12512.2 | 3753.66 |
| Over 120 | 70658.1 | 0.5 | 35329.1 | 27110 | 13555 |
| Reserve required | 685246 |   | 52255.3 | 681371 | 37842.3 |
| The two right-hand columns show the uncorrected aging without Halvorsen, for comparison. Most of the increase is the five museum and college customers going back to their true due dates. |   |   |   |   |   |
| Entry to get there |   |   |   |   |   |
| Balance of 1290 per trial balance |   |   | 30807.4 |   |   |
| Halvorsen write-off charged to it (GJ-0930-09) |   |   | -9050 |   |   |
| Balance before this entry |   |   | 21757.4 |   |   |
| Reserve required |   |   | 52255.3 |   |   |
| GJ-0930-11: debit 6200, credit 1290 |   |   | 30497.9 |   |   |
| Halvorsen is out of the table because it is written off. No other customer is reserved on its own. |   |   |   |   |   |
| South Park INV-10225 (1,780.00, disputed with the card company) is in the table at 2%, 35.60. You may want to reserve it separately once we know the reason. |   |   |   |   |   |
| Pacific Rim INV-10142 is in at the full 11,350.00. The 7,500.00 deposit is for Phase 2 and stays in 2300. |   |   |   |   |   |

**Sheet: 8 Customer balances**

| Customers whose September 30 balance changes |   |   |   |   |   |
|---|---|---|---|---|---|
| For the October statements. Hold these statements until the billing changes in tab 4 are in. |   |   |   |   |   |
| Cust. no. | Customer | Old balance | New balance | Change | Why, and what to watch on the statement |
| 1007 | Buena Vista Print Cabinet | 0 | -3475 | -3475 | June credit CR 7719 restored. Being held for Jan-Mar 2027, as the old record says. |
| 1018 | Telegraph Contemporary | 2172.2 | 895 | -1277.2 | Credit CR 5512 restored and two late charges off. 26-0623 is fully paid. |
| 1022 | Fairmile Collection | 1605 | 7820 | 6215 | A payment entered twice. INV-10104 and part of INV-10248 were never paid. They have not been chased, so call first. |
| 1024 | Garnet &amp; Lowe Auctioneers | 6075 | 9000 | 2925 | CK 8806 came in October 1. The customer has paid; show the check on the statement. |
| 1029 | Ingleside Cultural Center | 5569.85 | 3342.01 | -2227.84 | Credit 26-C014 restored; three late charges reduced. |
| 1032 | Estate of Lionel Abernathy | 5413.1 | 77.7 | -5335.4 | Corvane paid 26-0501 for the estate on 8/6. Only LC-0007 of July 31 is left. |
| 1039 | Marchetti Modern | 2850 | 5700 | 2850 | The Bill.com payment was Sandoval's. INV-10191 (August storage) is unpaid. Marchetti has been shown as paid since August, so call first. |
| 1041 | Corvane Registrars | -1450 | 7770 | 9220 | 9,220.00 moves to Abernathy and Okafor-Lindh. Corvane owes 26-0733 and INV-10116, which it says are with its client for approval. |
| 1044 | Halvorsen Project Space LLC | 9835.82 | 0 | -9835.82 | Written off August 14. Send no statement. |
| 1045 | Moraga Family Office | 11205 | 13950 | 2745 | CK 3391 came in October 1. The customer has paid; show the check on the statement. |
| 1047 | Okafor-Lindh Collection | 4161.2 | 0 | -4161.2 | Corvane paid 26-0673 on 8/6. Nothing is owed. |
| 1049 | Pacific Rim Maritime Museum | 3907.75 | 11407.8 | 7500 | The 7,500.00 deposit belongs to Phase 2. INV-10142 is unpaid in full, 34 days past due. Late charge stays at 57.75. |
| 1053 | Quill &amp; Anchor Gallery | 0 | -2315 | -2315 | Old credit CR 1182 restored. No valid address, so send no statement. |
| 1058 | Sandoval Contemporary | 2892.75 | -42.75 | -2935.5 | Paid August 20. Late charges off, 42.75 left as a credit as the customer asked. |
| 1061 | Silver Terrace Gallery | 0 | -684.5 | -684.5 | Old credit CR 2207 restored. Inactive since 2023, so send no statement. |
| 1063 | South Park Poster House | 1583.22 | 3363.22 | 1780 | Card payment of INV-10225 reversed by the bank September 16. Find out why before sending. |
| 1064 | Sutro Heights Gallery | 32889.7 | 27649.7 | -5240 | INV-10456 moves to October. Job finished October 6. |
| 1070 | Van Ness Auction Rooms | 0 | 2824.25 | 2824.25 | CK 14227 came in October 1. The customer has paid; show the check on the statement. |
|   | Total, 18 customers | 88710.6 | 87282.4 | -1428.21 |   |
|   | All other customers | 591446 | 591446 | 0 |   |
|   | Total receivables | 680157 | 678728 | -1428.21 |   |
| Balance stays the same but the statement will look different |   |   |   |   |   |
| 1004 | Aldergate Museum of Design | 23245.5 | 23245.5 | 0 | True dates go back on 26-0356, 26-0375. They will show as much older than on the last statement, so call before it goes. |
| 1015 | Eastmoor University Art Collection | 27604.2 | 27604.2 | 0 | True dates go back on 26-0364, 26-0397. They will show as much older than on the last statement, so call before it goes. |
| 1026 | Hawthorne Lane Holdings | 11256 | 11256 | 0 | The 9,600.00 deposit moves from on account to INV-10379, leaving 11,256.00 due on it October 4. |
| 1033 | Kearney Institute for Asian Art | 31027.6 | 31027.6 | 0 | True dates go back on 26-0347, 26-0391. They will show as much older than on the last statement, so call before it goes. |
| 1052 | Pier Nine History Center | 22994.5 | 22994.5 | 0 | True dates go back on 26-0371. They will show as much older than on the last statement, so call before it goes. |
| 1066 | Thornbury College Galleries | 21239.8 | 21239.8 | 0 | True dates go back on 26-0350, 26-0428. They will show as much older than on the last statement, so call before it goes. |

**Sheet: 9 Late charges**

| Late charges: what was charged and what policy allows |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 1.5% of the open amount of invoices more than 30 days past due on July 31, August 31 and September 30. I recomputed all 131 charges; only these change. |   |   |   |   |   |   |   |   |   |
| Cust. no. | Customer | Late charge | Date | On invoice | Should have been open | Charged | Should be | Take off | Why |
| 1018 | Telegraph Contemporary | LC-0033 | 2026-08-31 | 26-0623 | 0 | 18.6 | 0 | 18.6 | 26-0623 was settled on 7/14 by CK 5588 plus credit CR 5512 |
| 1018 | Telegraph Contemporary | LC-0088 | 2026-09-30 | 26-0623 | 0 | 18.6 | 0 | 18.6 | 26-0623 was settled on 7/14 by CK 5588 plus credit CR 5512 |
| 1029 | Ingleside Cultural Center | LC-0005 | 2026-07-31 | 26-0388 | 3198.1 | 79.95 | 47.97 | 31.98 | Charged on 5,330.00; credit 26-C014 leaves 3,198.10 open |
| 1029 | Ingleside Cultural Center | LC-0035 | 2026-08-31 | 26-0388 | 3198.1 | 79.95 | 47.97 | 31.98 | Charged on 5,330.00; credit 26-C014 leaves 3,198.10 open |
| 1029 | Ingleside Cultural Center | LC-0090 | 2026-09-30 | 26-0388 | 3198.1 | 79.95 | 47.97 | 31.98 | Charged on 5,330.00; credit 26-C014 leaves 3,198.10 open |
| 1032 | Estate of Lionel Abernathy | LC-0039 | 2026-08-31 | 26-0501 | 0 | 77.7 | 0 | 77.7 | 26-0501 was paid 8/6. LC-0007 of 7/31 stays: it was 33 days past due then |
| 1032 | Estate of Lionel Abernathy | LC-0092 | 2026-09-30 | 26-0501 | 0 | 77.7 | 0 | 77.7 | 26-0501 was paid 8/6. LC-0007 of 7/31 stays: it was 33 days past due then |
| 1044 | Halvorsen Project Space LLC | LC-0011 | 2026-07-31 | 26-0367 | 0 | 68.43 | 0 | 68.43 | Controller email 8/14/26 |
| 1044 | Halvorsen Project Space LLC | LC-0012 | 2026-07-31 | 26-0369 | 0 | 44.7 | 0 | 44.7 | Controller email 8/14/26 |
| 1044 | Halvorsen Project Space LLC | LC-0013 | 2026-07-31 | 26-0377 | 0 | 14.03 | 0 | 14.03 | Controller email 8/14/26 |
| 1044 | Halvorsen Project Space LLC | LC-0014 | 2026-07-31 | 26-0410 | 0 | 14.03 | 0 | 14.03 | Controller email 8/14/26 |
| 1044 | Halvorsen Project Space LLC | LC-0054 | 2026-08-31 | 26-0367 | 0 | 68.43 | 0 | 68.43 | Controller email 8/14/26 |
| 1044 | Halvorsen Project Space LLC | LC-0055 | 2026-08-31 | 26-0369 | 0 | 44.7 | 0 | 44.7 | Controller email 8/14/26 |
| 1044 | Halvorsen Project Space LLC | LC-0056 | 2026-08-31 | 26-0377 | 0 | 14.03 | 0 | 14.03 | Controller email 8/14/26 |
| 1044 | Halvorsen Project Space LLC | LC-0057 | 2026-08-31 | 26-0410 | 0 | 14.03 | 0 | 14.03 | Controller email 8/14/26 |
| 1044 | Halvorsen Project Space LLC | LC-0103 | 2026-09-30 | 26-0367 | 0 | 68.43 | 0 | 68.43 | Controller email 8/14/26 |
| 1044 | Halvorsen Project Space LLC | LC-0104 | 2026-09-30 | 26-0369 | 0 | 44.7 | 0 | 44.7 | Controller email 8/14/26 |
| 1044 | Halvorsen Project Space LLC | LC-0105 | 2026-09-30 | 26-0377 | 0 | 14.03 | 0 | 14.03 | Controller email 8/14/26 |
| 1044 | Halvorsen Project Space LLC | LC-0106 | 2026-09-30 | 26-0410 | 0 | 14.03 | 0 | 14.03 | Controller email 8/14/26 |
| 1047 | Okafor-Lindh Collection | LC-0058 | 2026-08-31 | 26-0673 | 0 | 60.6 | 0 | 60.6 | 26-0673 was paid 8/6, before it was 31 days past due |
| 1047 | Okafor-Lindh Collection | LC-0107 | 2026-09-30 | 26-0673 | 0 | 60.6 | 0 | 60.6 | 26-0673 was paid 8/6, before it was 31 days past due |
| 1058 | Sandoval Contemporary | LC-0067 | 2026-08-31 | 26-0741 | 0 | 42.75 | 0 | 42.75 | 26-0741 was paid 8/20. Sandoval email 9/18/26 asks for the credit |
| 1058 | Sandoval Contemporary | LC-0123 | 2026-09-30 | 26-0741 | 0 | 42.75 | 0 | 42.75 | 26-0741 was paid 8/20 |
|   | Total to take off |   |   |   |   | 1062.72 | 143.91 | 918.81 |   |
| Late charges the system missed because of these errors. Policy section 4 says they are not billed afterwards, so nothing is added. |   |   |   |   |   |   |   |   |   |
| 1004 | Aldergate Museum of Design | none | 2026-07-31 | 26-0356 | 7420 | 0 | 111.3 | -111.3 | Wrong due date at conversion |
| 1004 | Aldergate Museum of Design | none | 2026-07-31 | 26-0375 | 3275 | 0 | 49.13 | -49.13 | Wrong due date at conversion |
| 1015 | Eastmoor University Art Collection | none | 2026-07-31 | 26-0364 | 6185 | 0 | 92.78 | -92.78 | Wrong due date at conversion |
| 1015 | Eastmoor University Art Collection | none | 2026-07-31 | 26-0397 | 4120 | 0 | 61.8 | -61.8 | Wrong due date at conversion |
| 1022 | Fairmile Collection | none | 2026-09-30 | INV-10104 | 4180 | 0 | 62.7 | -62.7 | Duplicate payment made it look paid |
| 1033 | Kearney Institute for Asian Art | none | 2026-07-31 | 26-0347 | 8930 | 0 | 133.95 | -133.95 | Wrong due date at conversion |
| 1033 | Kearney Institute for Asian Art | none | 2026-07-31 | 26-0391 | 5215 | 0 | 78.23 | -78.23 | Wrong due date at conversion |
| 1041 | Corvane Registrars | none | 2026-08-31 | 26-0733 | 4865 | 0 | 72.98 | -72.98 | Payment was applied to this invoice in error |
| 1041 | Corvane Registrars | none | 2026-09-30 | 26-0733 | 4865 | 0 | 72.98 | -72.98 | Payment was applied to this invoice in error |
| 1041 | Corvane Registrars | none | 2026-09-30 | INV-10116 | 2905 | 0 | 43.58 | -43.58 | Payment was applied to this invoice in error |
| 1049 | Pacific Rim Maritime Museum | LC-0113 | 2026-09-30 | INV-10142 | 11350 | 57.75 | 170.25 | -112.5 | Charged on 3,850.00 because the deposit was applied |
| 1052 | Pier Nine History Center | none | 2026-07-31 | 26-0371 | 4675 | 0 | 70.13 | -70.13 | Wrong due date at conversion |
| 1052 | Pier Nine History Center | none | 2026-07-31 | 26-0458 | 2790 | 0 | 41.85 | -41.85 | Wrong due date at conversion |
| 1066 | Thornbury College Galleries | none | 2026-07-31 | 26-0350 | 5860 | 0 | 87.9 | -87.9 | Wrong due date at conversion |
| 1066 | Thornbury College Galleries | none | 2026-07-31 | 26-0428 | 3465 | 0 | 51.98 | -51.98 | Wrong due date at conversion |
|   | Total missed, not billed |   |   |   |   |   |   | -1143.79 |   |

**Sheet: 10 What was checked**

| What was checked, and what was left alone |   |   |
|---|---|---|
| For Jessica Jensen's review. |   |   |
| Area | What was compared | Result |
| Opening balance | Old system aging June 30 (205 items, 520,086.13) to ledger 1200 at June 30, and item by item to the load file | Aging agrees with ledger. Load file: errors 1 and 3 |
| Batches | Every billing batch to its ledger journal, by total and by revenue and tax account | Errors 12, 13 and 14. All other batch totals agree |
| Checks and ACH | All 287 receipts logged July 6 to September 30 to billing and ledger, by date, payer, reference and amount; stated invoices to invoices paid | Errors 4, 5, 6, 7 and 8. Deposits are correctly outside billing for Kingfisher, Esplanade and Rincon Plaza |
| Checks after quarter end | CR-0930B and CR-1002 to the October page of the log | Error 16. The ledger date of October 1 is right |
| Cards | All 47 processor lines dated to September 30 to billing, and every payout to the ledger | Errors 17, 18 and 19 |
| Job invoices | All 285 job invoices to the job list: customer, price, finish date, sales tax at 8.625% on crating | Error 15. Nothing else billed early, late or at a wrong price |
| Storage | 57 customers, July, August and September | Same customers and amounts each month |
| Late charges | All 131 charges recomputed from corrected balances and dates | Error 11 |
| Deposits | Deposit register (29,525.00) to ledger 2300 (39,125.00) | Agree after GJ-0930-04. Includes 1,875.00 for Harrow &amp; Vale, which closed |
| Remittances in the mail folder | Grand View 7/13 and 9/14, Richmond District 8/25, Corbett Heights 9/22, Presidio Heights 8/10 and 8/12 | All applied as the customer asked. No change |
| Presidio Heights, 3,150.00 | CK 20418 (received 8/12) pays INV-10031, July. CK 20431 (received 8/14) pays INV-10188, August | Two real payments. The handover note is mistaken |
| Corrected balances | Each customer's balance rebuilt separately from the old aging, job list, storage, receipts log and card activity | Agrees with tab 5 for every customer |
| Not in the folder: bank statements | Receipts were checked to the front desk log, not to the bank | Jessica may want to see the bank statements |
| Not in the folder: credit memo backup | Six credit memos, 3,792.50. Amounts agree between records except error 12, but I have only their one-line reasons | Operations should have the paperwork |
| Job numbers not on the list | J26-260, 268, 307, 400, 429, 495 and 505 do not appear on the job list | Ask Malia whether any was a finished job we have not billed |
