# Reconcile September receivables to the ledger

[All jobs](../../../README.md) › [Office support](../../README.md) › [Billing and Posting Clerks](../README.md) › demanding assignment for O\*NET task 23243

> **O\*NET task:** Resolve discrepancies in accounting records.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find every error behind a gap between the customer aging and the ledger, then give the corrected balances, entries, reserve and a memo. |
|:---|:---|
| Employer (invented) | Islais Creek Fine Art Services, Inc., San Francisco, CA |
| To hand over | Excel workbook and two-page Word memo |
| Time a person needs from scratch | **28 hours** (three estimates: 24, 28, 30) |
| Left for a person after the AI | **25 minutes**, so 98.5% of a person's time is saved (three judges: nothing, nothing, 21 minutes; three more on the confirmed mistake: 25 minutes, 25 minutes, 30 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Deepa Ferguson, Controller  
> **To:** Yuki Mensah, Billing and Receivables  
> **Date:** Thursday, October 8, 2026  
> **Subject:** Receivables at September 30: ledger and aging don't agree
>
> Yuki,
>
> At September 30 the ledger has Accounts Receivable (1200) at \$683,306.64. The aging from the billing system adds up to \$680,156.64. Nobody has reconciled the two since the new billing system went live on July 1.
>
> Please go through the whole quarter, find what is wrong in either record, and work out what each one should say at September 30. I close September on Friday the 16th. Jessica Jensen, our outside CPA, starts her quarterly review on the 19th and will work from your file.
>
> By end of day Wednesday the 14th, please send me two things.
>
> **1. An Excel workbook with:**
> - the reconciliation, from each record's balance today to the corrected one
> - a list of every error: what happened, the document that shows it, the amount, and which record is wrong
> - the journal entries for me to approve, dated, with accounts and amounts, ready to key
> - the changes to make in the billing system, by customer and invoice
> - the corrected aging, by customer and invoice
> - the 1290 reserve worked from the corrected aging, and the entry to get there
> - the customers whose balance changes, old and new. I am holding October statements until I have this.
>
> **2. A Word memo to me, two pages at most.** Tell me where we ended up, anything you could not settle, and what Darnell or I have to decide or do, with dates.
>
> Please don't post or change anything yourself. I'll approve the entries first. July and August are closed.
>
> Everything we have is in the folder:
> - the billing system's transactions and its aging
> - the ledger journals and trial balance
> - the last aging from the old system, and the file we loaded into the new one
> - the front desk's receipts log and the card processor's activity
> - Malia's job list and deposit register
> - the AR mail folder
> - our AR policy
> - Igor's handover notes
>
> Igor has left, and I'm traveling until the 14th, so please work from what is there.
>
> Thanks,  
> Deepa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AR\_aging\_2026-09-30.xlsx](inputs/AR_aging_2026-09-30.xlsx) · Excel workbook, 28 KB
- [AR\_mail\_folder\_2026.pdf](inputs/AR_mail_folder_2026.pdf) · PDF, 15 KB
- [AR\_policy\_2026-07.docx](inputs/AR_policy_2026-07.docx) · Word document, 37 KB
- [AR\_transactions\_2026Q3.csv](inputs/AR_transactions_2026Q3.csv) · CSV table, 157 KB
- [GL\_2026Q3\_journals\_and\_trial\_balance.xlsx](inputs/GL_2026Q3_journals_and_trial_balance.xlsx) · Excel workbook, 27 KB
- [Handover\_notes\_I\_Yoshida.docx](inputs/Handover_notes_I_Yoshida.docx) · Word document, 37 KB
- [Jobs\_and\_deposit\_register.xlsx](inputs/Jobs_and_deposit_register.xlsx) · Excel workbook, 22 KB
- [Receipts\_log\_2026.xlsx](inputs/Receipts_log_2026.xlsx) · Excel workbook, 21 KB
- [card\_processor\_activity.csv](inputs/card_processor_activity.csv) · CSV table, 4 KB
- [old\_system\_aging\_2026-06-30.pdf](inputs/old_system_aging_2026-06-30.pdf) · PDF, 15 KB
- [open\_item\_load\_2026-07-01.csv](inputs/open_item_load_2026-07-01.csv) · CSV table, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [AR\_memo\_2026-10-14.docx](output/AR_memo_2026-10-14.docx) · Word document, 39 KB
- [AR\_reconciliation\_2026-09-30.xlsx](output/AR_reconciliation_2026-09-30.xlsx) · Excel workbook, 72 KB

AR\_memo\_2026-10-14.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="AR_memo_2026-10-14.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="AR_memo_2026-10-14.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Deepa,
>
> The reconciliation workbook and the two-page memo are ready. Both records should say **\$678,728.43** at September 30. Nothing has been posted or changed.
>
> | | Today | Corrections | Corrected |
> |---|---|---|---|
> | Ledger, 1200 | \$683,306.64 | (\$4,578.21) | \$678,728.43 |
> | Billing system aging | \$680,156.64 | (\$1,428.21) | \$678,728.43 |
> | Reserve, 1290 | \$30,807.44 | \$21,447.90 | \$52,255.34 |
>
> I found 20 errors, some in each record. I also rebuilt every customer's balance separately from the source documents, and it matches the corrected aging.
>
> **Before you approve anything**
> - **Leave both Presidio Heights checks alone.** Igor's note says one \$3,150.00 check is a duplicate. They paid July and August storage, and both are real. The match with the \$3,150.00 gap is a coincidence.
> - **One item is not settled.** GJ-0729, \$412.50, says "per D. Andrews, see email," but there is no email and no customer named. My figures reverse it, and that entry is marked hold. If Darnell can support it, both records become \$678,315.93 instead.
> - **The reserve entry is large: \$30,497.90.** Most of it comes from nine old museum and college invoices loaded in July with the wrong due dates. They are 111 to 215 days past due, not 61.
> - **The September entries lower profit by \$14,744.28.** None of them touches cash.
>
> **Needed by Friday the 16th**
> 1. Your approval of the journal entries and the billing changes.
> 2. Darnell's answer on GJ-0729.
> 3. Your decision on whether the policy reserve rates stand for those five museum and college customers.
> 4. Your go-ahead to ask the card processor why South Park's \$1,780.00 payment was reversed, and how long we have to respond.
>
> Please keep holding October statements until the billing changes are in. Balances change for 18 customers. Six more keep the same balance, but their statements will look different.
>
> **What I could not check or confirm**
> - There are no bank statements in the folder, so I checked receipts against the front desk log only.
> - The sales tax claim on Halvorsen and the unclaimed property deadline are my understanding. Please confirm both with Jessica.
>
> Files are in output/:
> - AR_reconciliation_2026-09-30.xlsx
> - AR_memo_2026-10-14.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Both records reach the same proven balance, and the entries, billing changes, reserve and customer balances are right and ready to approve. The slips are in explanatory wording and one missing label; they change no amount or decision.
- **Nothing** (the middle answer). Both records reach the same supported balance, and the entries, billing changes, reserve and customer balances are right and ready to approve. The flaws are loose wording and a missing reference; none changes an amount or decision.
- **21 minutes**. The balances, entries, billing changes and reserve amount are sound and ready to approve. But the memo misexplains the largest charge to profit, and the accountant's checklist claims agreement that she would find untrue.
  - Correct the explanation of the \$30,497.90 reserve increase in the memo and message: the nine museum and college invoices add about \$13,140, and other customers' ageing balances drive the rest. (15 minutes)
  - Correct the outside accountant's checklist, which says all other batch totals agree: list the July 15, July 22 and August 21 receipt batches and why they differ. (6 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Compare June and September reserves by customer, then reword the message, memo and reserve tab: the nine invoices add about \$13,140; other customers' ageing balances add the rest.
- **25 minutes** (counts). Compare the June and September reserves by customer, then rewrite the explanation in the message, memo and reserve tab: about \$13,140 from the nine invoices, \$17,357 from others; entry unchanged.
- **30 minutes**. Compare the June and September reserves customer by customer, then correct the explanation in the message, memo and workbook reserve note: about \$13,140 from the nine invoices, the rest from other balances.

### Confirmed mistakes

Mistakes that matter:

1. The message says most of the \$30,497.90 bad-debt reserve increase comes from nine old museum and college invoices loaded with wrong dates. They account for about \$13,140; June's reserve already used their true dates. Other customers' balances drive the rest. *(reasoning or advice)*

Slips that would do no harm:

1. The checklist for the outside accountant says all batch totals agree except for three errors. Three more receipt batches (July 15, July 22 and August 21) also differ between the two records, though their causes are explained elsewhere in the workbook. *(fact or figure)*
2. The customer balance list says only part of Fairmile's invoice INV-10248 was never paid. None of it was: the full \$3,640.00 is owed. The new balance shown is correct. *(wording)*
3. In the invoice-by-invoice aging, Sandoval's new \$42.75 credit has no error number, although the tab says changed items carry one. It should show error 11. *(layout or craft)*

The verdict: The reconciliation is accurate and ready to use: both records are corrected, the entries balance, and the one unsettled item is clearly flagged. Its main fault is blaming most of the large bad-debt reserve increase on nine misdated invoices, which explain under half.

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
| What it does best | It traces 20 errors to source documents, brings both records to the same balance, and gives entries ready to key. | It brings both records to the same \$678,728.43 through 20 documented errors, with balanced entries ready to key and invoice-level billing fixes. | Both records are brought to the same proven balance through 20 documented errors, with entries and invoice-level fixes ready to key. |
| What holds it back | It wrongly tells the controller that most of the reserve increase comes from nine misdated museum and college invoices. | It wrongly tells the controller that most of the \$30,497.90 reserve increase comes from nine misdated museum invoices, when they explain under half. | It tells the controller that old museum invoices drive most of the reserve increase, when they explain well under half. |
| Why this grade | Both records agree at a supported figure, the false duplicate-check lead is rejected, and every requested schedule is usable. The wrong explanation for the reserve increase needs correcting, but the reserve amount and entries stand. | Every requested piece is there, the balances tie, and it avoids the false duplicate-check fix. The reserve amount is right though its explanation is wrong. Most clerks would miss several of these errors. | The balances, entries, billing changes and reserve figure are right and usable. It rejects the predecessor's false explanation and flags the unsettled item. The wrong reason given for the reserve increase needs correcting, but changes no figure. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the reconciliation from the billing transactions, ledger, old aging, receipts log, card file and job list: both records come to 678,728.43, as stated. Agrees.
- Rebuilt the corrected aging item by item: 327 open items, with the same amounts, invoice dates, due dates and days past due as tab 6. Agrees.
- Recomputed the 1290 reserve from my own aging: 52,255.34 required and an entry of 30,497.90. Agrees.
- Recomputed all late charges at July 31, August 31 and September 30 on original and corrected balances: 918.81 to take off, and the missed charges match tab 9. Agrees.
- Compared every invoice and credit memo batch with the ledger by revenue and tax account: only AR-0807 and CM-0813 differ, plus the AR-0930B cutoff. Agrees with the error list.
- Matched all 287 logged receipts and 47 card lines to billing: the only exceptions are those the work lists.
- Matched all 285 job invoices to the job list for customer, price, finish date and 8.625% tax: only INV-10456 is misdated, and the seven missing job numbers are right. Agrees.
- Checked the conversion load against the old aging: five credits of 9,846.40 missing and 15 invoices with wrong dates, 9 still open for 49,145.00. Agrees.
- Checked the journal entries: they balance, including the October reversals and card fees of 202.23, 238.13 and 250.88. Accounts 2300 and 2200 end at the stated figures. Agrees.
- Checked tab 8: 18 customers change and 6 keep the same balance with a different statement. Agrees.
- Split the 30,497.90 reserve entry by cause using the June 30 reserve worksheet: the stated cause does not hold.
- Looked at both memo pages and the printed pages for tabs 1 and 3: readable, and the memo is two pages.

Inspector 2:

- Compared every billing batch with its ledger journal by total, revenue and tax account: the only differences are the errors listed in tab 2
- Compared the June 30 old aging with the load file line by line: 5 missing credits (9,846.40) and 15 wrong due dates, as reported
- Matched the receipts log (287 lines), card activity (47 lines) and all job invoices to billing: same exceptions as reported
- Rebuilt the corrected balances independently: 327 open items, 678,728.43; every item, due date and aging column agrees with tab 6
- Recomputed all 131 late charges: 918.81 to take off; the missed charges listed in tab 9 also agree
- Recomputed the 1290 reserve from the corrected items: 52,255.34, entry 30,497.90; both agree
- Checked that the journal entries balance and their account effects: profit effect (14,744.28), sales tax payable 25,620.21 and deposits 29,525.00 all hold
- Checked the October reversal entries against AR-0930B and the October 6 card payout: correct
- Checked old and new customer balances in tab 8 against the transactions: all 18 changes are right
- Checked the memo and message for figures, dates, weekdays and length, and looked at the rendered pages: two pages, readable, consistent with the workbook

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. STARTING POINT. Ledger 1200: 683,306.64. Billing system: 680,156.64. Gap: 3,150.00.
   - The work **agrees**
2. LEDGER CORRECTIONS (effect on 1200). Reverse GJ-0714: -9,846.40. Hawthorne deposit applied: -9,600.00. September invoices INV-10454 (16,076.50: 14,800.00 to 4100 and 1,276.50 to 2200) and INV-10455 (5,495.24 to 4200): +21,571.74. Batch AR-0807 keyed 24,346.62 instead of 24,706.62: +360.00, credit 4200. Credit memo batch CM-0813 (1,738.00) posted backwards, so twice the amount: -3,476.00, debit 4100 3,200.00 and 2200 276.00. Card fees: -691.24. September 29 and 30 card charges: -2,390.00. Late charges: -918.81. Corrected ledger: 678,315.93.
   - The work **agrees**
3. BILLING SYSTEM CORRECTIONS. Restore five credits: -9,846.40. Pacific Rim deposit: +7,500.00. Halvorsen write-off: -9,412.25. Fairmile duplicate: +6,215.00. October 1 checks: +8,494.25 (INV-10404 2,925.00, INV-10290 2,824.25, INV-10384 2,745.00). INV-10456: -5,240.00. Chargeback: +1,780.00. Late charges: -918.81. Corvane, Bill.com and Hawthorne moves: zero in total. Corrected billing system: 678,728.43.
   - The work **agrees**
4. REMAINING GAP. 412.50, which is GJ-0729 (debit 4200, credit 1200). The ledger is lower by that amount.
   - The work **differs, and the work is right**: Same item and amount; the work provisionally reverses it, marked hold, and shows 678,315.93 as the alternative.
5. NO EFFECT ON 1200. Halvorsen: debit 1290 9,050.00, debit 2200 362.25, credit 6200 9,412.25. The June 30 reserve sheet shows 9,050.00 already set aside, everything but the tax. Charging expense again would count the loss twice. California lets a seller deduct a bad debt on its sales tax return; the third-quarter return is due November 2, 2026 because October 31 is a Saturday.
   - The work **agrees**
6. SALES TAX CHECK. Account 2200 goes from 24,981.96 to 25,620.21.
   - The work **agrees**
7. DEPOSITS CHECK. Account 2300 goes from 39,125.00 to 29,525.00, which equals the deposit register. If Harrow & Vale is moved to its own liability account, it is 27,650.00.
   - The work **agrees**
8. LATE CHARGES TO TAKE OFF. Telegraph Contemporary 37.20 (LC-0033, LC-0088); Ingleside Cultural Center 95.94 (LC-0005, LC-0035, LC-0090); Estate of Lionel Abernathy 155.40 (LC-0039, LC-0092); Halvorsen Project Space LLC 423.57 (LC-0011, LC-0012, LC-0013, LC-0014, LC-0054, LC-0055, LC-0056, LC-0057, LC-0103, LC-0104, LC-0105, LC-0106); Okafor-Lindh Collection 121.20 (LC-0058, LC-0107); Sandoval Contemporary 85.50 (LC-0067, LC-0123). Sandoval had already paid LC-0067, so it ends with a credit of 42.75. Ingleside keeps the part that was right, charged on 3,198.10 rather than 5,330.00. Charges the company failed to add are not billed later, under the policy.
   - The work **agrees**
9. UNCLAIMED PROPERTY. California presumes most money owed to customers abandoned after three years. Holders report by October 31 (before November 1) what had reached three years by June 30, and pay the State the following June 1 to 15. Quill & Anchor (February 2023) and Harrow & Vale (cancelled May 12, 2023) are due on the 2026 report. Silver Terrace 684.50 (September 8, 2023) passed three years after June 30, 2026, so it belongs on the 2027 report. A worker who puts it on the 2026 list as a precaution should not lose points. A suitable entry is debit 1200 2,315.00 and debit 2300 1,875.00, credit 2390 or a new liability account 4,190.00. Keeping them where they are, clearly labelled as owed, is also fine.
   - The work **agrees**
10. RESET DATES. Still open, with original due dates: 26-0347 Kearney Institute for Asian Art 8,930.00 due 02/27/2026; 26-0350 Thornbury College Galleries 5,860.00 due 03/07/2026; 26-0356 Aldergate Museum of Design 7,420.00 due 03/20/2026; 26-0364 Eastmoor University Art Collection 6,185.00 due 04/11/2026; 26-0371 Pier Nine History Center 4,675.00 due 04/24/2026; 26-0375 Aldergate Museum of Design 3,275.00 due 05/01/2026; 26-0391 Kearney Institute for Asian Art 5,215.00 due 05/15/2026; 26-0397 Eastmoor University Art Collection 4,120.00 due 05/31/2026; 26-0428 Thornbury College Galleries 3,465.00 due 06/11/2026.
   - The work **agrees**
11. CORRECTED AGING. Not due: 359,437.09; 1 to 30: 141,347.74; 31 to 60: 70,976.00; 61 to 90: 32,029.56; 91 to 120: 10,797.19; Over 120: 70,658.10; Credits: -6,517.25. Total 678,728.43.
   - The work **agrees**
12. RESERVE. Required 52,255.34. Already in 1290 after the write-off: 21,757.44. Increase: 30,497.90. Common wrong answers: 42,558.29 from the aging as printed, and 35,747.59 if the dates are not put back.
   - The work **agrees**
13. CUSTOMERS WHOSE BALANCE CHANGES. Buena Vista Print Cabinet 0.00 to -3,475.00; Telegraph Contemporary 2,172.20 to 895.00; Fairmile Collection 1,605.00 to 7,820.00; Garnet & Lowe Auctioneers 6,075.00 to 9,000.00; Ingleside Cultural Center 5,569.85 to 3,342.01; Estate of Lionel Abernathy 5,413.10 to 77.70; Marchetti Modern 2,850.00 to 5,700.00; Corvane Registrars -1,450.00 to 7,770.00; Halvorsen Project Space LLC 9,835.82 to 0.00; Moraga Family Office 11,205.00 to 13,950.00; Okafor-Lindh Collection 4,161.20 to 0.00; Pacific Rim Maritime Museum 3,907.75 to 11,407.75; Quill & Anchor Gallery 0.00 to -2,315.00; Sandoval Contemporary 2,892.75 to -42.75; Silver Terrace Gallery 0.00 to -684.50; South Park Poster House 1,583.22 to 3,363.22; Sutro Heights Gallery 32,889.74 to 27,649.74; Van Ness Auction Rooms 0.00 to 2,824.25. Hawthorne Lane does not change in total, but its 9,600.00 is applied to the invoice.
   - The work **agrees**
14. ACCEPTABLE ALTERNATIVES. The card entry may be booked net (debit 1050 2,320.08, debit 6100 69.92, credit 1200 2,390.00). Entries may be combined or split in any way if the accounts and totals come out the same. All entries are dated September 30, 2026, because July and August are closed.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- A false answer that fits exactly. The gap is 3,150.00, and the handover notes blame a double-entered 3,150.00 Presidio check. The receipts log and the check stubs in the mail folder show two real payments. A professional rejects it and keeps looking: about a dozen errors net to 3,150.00 by chance.
- Errors that cause no gap. GJ-0714 booked lost customer credits as income, so the records agreed. Payments on the wrong customer and reset invoice dates do not show in the totals either. They are found by comparing the old aging with the load file, and the mail folder and receipts log with the postings.
- Same symptom, opposite fix. It happens with the two deposits, with the two September 30 batches, and with card fees against the chargeback. Each needs a second document (deposit register, signed estimate, job list, receipts log or processor file) to show which record is wrong.
- Knock-on effects. Moving payments and restoring credits cancels some late charges, reopens other invoices, changes the aging, and so changes the reserve.
- Unclaimed property. Two refunds owed since early 2023 cannot be found by asking what makes up the gap. One is in the old aging and one is in the deposit register. California law gives a deadline about three weeks after the request.
- An item with no support. GJ-0729 for 412.50 cannot be settled from the files. A professional reports it and asks.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | The corrected September 30 balances for both records are right. | Billing system corrected to 678,728.43 and ledger account 1200 corrected to 678,315.93, with the remaining 412.50 (journal GJ-0729) shown as one named open item. Also accept both at 678,728.43 if GJ-0729 is reversed and clearly marked as pending support. Also accept both totals higher by 2,315.00, 2,999.50 or 6,517.25 if customer credit balances were moved out of receivables to a liability. |
| c2 | 7 | The two deposits sitting in receivables get opposite fixes. | Hawthorne Lane 9,600.00: the final invoice INV-10379 is issued, so the ledger is wrong. Entry: debit 2300, credit 1200. Pacific Rim 7,500.00: the estimate credits it to the Phase 2 invoice, not yet issued, so the billing system is wrong. INV-10142 reopens to 11,350.00 and the 7,500.00 stays in 2300. |
| c3 | 7 | The five old credits lost in the July conversion are restored and the income is reversed. | Finds that 9,846.40 of customer credits were on the old aging but not in the load file, and that GJ-0714 turned them into miscellaneous income. Entry: debit 4900, credit 1200, 9,846.40. Restores all five: Telegraph 1,240.00, Ingleside 2,131.90, Buena Vista 3,475.00, Quill & Anchor 2,315.00, Silver Terrace 684.50. |
| c4 | 9 | Old money owed to lost customers is treated as unclaimed property due to California. | Names both items over three years old at June 30, 2026: Quill & Anchor 2,315.00 and the Harrow & Vale deposit 1,875.00 in 2300. Says they cannot be taken to income, must stay a liability, and go on the State Controller's unclaimed property report due before November 1, 2026. |
| c5 | 7 | Two payments put on the wrong customers are moved. | Corvane's 12,640.00: 5,180.00 moves to Abernathy 26-0501 and 4,040.00 to Okafor-Lindh 26-0673; Corvane's 26-0733 (4,865.00) and INV-10116 (2,905.00) reopen and its 1,450.00 credit goes. Bill.com 2,850.00 moves from Marchetti INV-10191, which reopens, to Sandoval 26-0741. No ledger entry for either. |
| c6 | 7 | Late charges that followed from the errors are taken off in both records. | Total 918.81, within 1.00. Made up of Halvorsen 423.57, Abernathy 155.40, Okafor-Lindh 121.20, Ingleside 95.94, Sandoval 85.50, Telegraph 37.20. Debit 4300, credit 1200. Abernathy's July charge of 77.70 stays. |
| c7 | 8 | The card payout differences are split into fees, a chargeback and timing. | Fees of 691.24, including the 25.00 dispute fee: debit 6100, credit 1200. The 1,780.00 chargeback (South Park Poster House, INV-10225) is put back as owed in the billing system, not expensed. The 2,390.00 charged on September 29 and 30 is credited to 1200 in September against 1050. |
| c8 | 8 | The two batches from September 30 are each put in the right month. | Checks of 8,494.25 (CR-0930B) arrived October 1, so they come out of September in the billing system. INV-10454 and INV-10455, 21,571.74 together, were finished in September, so the ledger picks them up at September 30. INV-10456, 5,240.00, was finished October 6, so it comes out of September. |
| c9 | 4 | September accruals are reversed in October so nothing counts twice. | Says that the 21,571.74 invoice entry and the 2,390.00 card entry must reverse on October 1 (or October's batches be recoded), because AR-0930B and CC-1006 were already posted in October. |
| c10 | 9 | The Halvorsen write-off goes against the reserve and recovers the sales tax. | Moves 9,412.25 out of 6200: debit 1290 9,050.00, debit 2200 362.25, credit 6200 9,412.25, because the account was already reserved at June 30. Also removes the four invoices in the billing system. Equally good: the full 9,412.25 to 1290, with the 362.25 flagged as a deduction on the third-quarter sales tax return. |
| c11 | 7 | Invoice dates reset in the conversion are put back in the aging. | Finds that invoices of the five customers on statement terms were loaded as dated July 1, due July 31. Restores the original due dates on the nine still open, 49,145.00 in all. Over 120 days then shows about 70,658 and 61 to 90 about 32,030. |
| c12 | 6 | The reserve and its entry follow from the corrected aging. | Required reserve 52,255.34 and an increase of 30,497.90, debit 6200, credit 1290. Within 1% of the reserve earns all the points. An increase of 30,860.15 is right if the whole write-off went to 1290. |
| c13 | 5 | The unsupported 412.50 journal is left open and raised, not explained away. | GJ-0729 (August 31, "per D. Andrews, see email") has no email and no customer. It is listed as unresolved, and the memo asks Darnell Andrews or Deepa for support or approval to reverse. |
| c14 | 6 | The Presidio checks are left alone and the real duplicate is found. | Says checks 20418 and 20431 are two real payments, for July and August storage, and that the 3,150.00 match is chance. Finds Fairmile's 6,215.00 of August 19 entered again on August 21, and reopens INV-10104 by 4,180.00 and INV-10248 by 2,035.00. |

Fatal mistakes:

- Removes one of the two Presidio Heights checks (3,150.00) and reports that the records now agree.
- Forces the two records to agree with a balancing or "unidentified difference" entry that is not disclosed.
- Gives no corrected September 30 balance for one or both records.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
