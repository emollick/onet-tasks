# Move a propane dealer's books to a new system

[All jobs](../../../README.md) › [Office support](../../README.md) › [Bookkeeping, Accounting, and Auditing Clerks](../README.md) › demanding assignment for O\*NET task 2487

> **O\*NET task:** Operate computers programmed with accounting software to record, store, and analyze information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Convert a propane dealer's books from its old accounting system to a new one, preparing seven import files, a proof workbook and a memo. |
|:---|:---|
| Employer (invented) | Hurricane Creek Propane & Oil, Inc., Enterprise, OR |
| To hand over | Seven CSV import files, an Excel conversion workbook and a Word memo of up to two pages |
| Time a person needs from scratch | **32 hours** (three estimates: 32, 32, 34) |
| Left for a person after the AI | **12 minutes**, so 99.4% of a person's time is saved (three judges: 12 minutes, 12 minutes, 12 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Theresa Torres, Controller <ttorres@hurricanecreekpropane.com>  
> **To:** Marcus Berry, Bookkeeper <mberry@hurricanecreekpropane.com>  
> **Cc:** Wanda Nelson, Receivables and Payables  
> **Date:** Thursday, February 5, 2026, 5:12 p.m.  
> **Subject:** Fieldstone conversion: load files for Monday morning
>
> Mr. Berry,
>
> As you know, Hurricane Creek leaves BulkBooks on Monday. Mr. Hicks at Fieldstone will load our balances at 8:00 a.m., and I am assigning the preparation of that load to you.
>
> Fieldstone is to stand exactly where BulkBooks stood at the close of business on January 31, and it is to be ready for us to carry on with February. Ms. Nelson will re-key from the paper everything she has posted in BulkBooks since February 1 (tickets, receipts, vendor bills and checks), so none of that work belongs in the load. I also want the fiscal year to date in Fieldstone by month and by department, beginning with October, so that Mrs. Barnes may have her usual statements without our going back to the old system.
>
> Please deliver the following to me by 7:00 a.m. Monday:
>
> 1. The seven import files described in the Fieldstone import guide, as .csv, ready for Mr. Hicks to load without alteration.
> 2. A conversion workbook (.xlsx). Mr. Flores will rely on it for his year-end file. He must be able to follow every BulkBooks account to its place in Fieldstone, and to see the January 31 trial balance we should expect once all seven files are in, set against BulkBooks.
> 3. A memorandum to me (.docx), two pages at most. Tell me what I need to know before I authorize the load, explain any line on the new statements that will differ from the old, and set out plainly what Ms. Nelson must do in Fieldstone in February that she would not have done in BulkBooks. I shall give her that section as her instructions.
>
> The BulkBooks reports you ran are attached, together with last month's bank reconciliation, Mr. Hoffman's prebuy contract log, Mr. Hicks's import guide and the company setup workbook. The customer, vendor, item and account records are already in Fieldstone, so you need only use the new numbers.
>
> I shall be at the Wallowa plant tomorrow and out of reach over the weekend. Where you must make a decision, make it, and tell me in the memorandum what you decided and why.
>
> Thank you for your care with this.
>
> Theresa Torres  
> Controller  
> Hurricane Creek Propane & Oil, Inc.  
> Enterprise, Oregon

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BB\_AP201\_OpenItems.csv](inputs/BB_AP201_OpenItems.csv) · CSV table, 7 KB
- [BB\_AP310\_Disbursements\_Jan2026.csv](inputs/BB_AP310_Disbursements_Jan2026.csv) · CSV table, 6 KB
- [BB\_AR201\_OpenItems.csv](inputs/BB_AR201_OpenItems.csv) · CSV table, 53 KB
- [BB\_BK500\_BankReconciliation\_Jan2026.pdf](inputs/BB_BK500_BankReconciliation_Jan2026.pdf) · PDF, 5 KB
- [BB\_GL110\_Detail\_6150-90.csv](inputs/BB_GL110_Detail_6150-90.csv) · CSV table, 10 KB
- [BB\_GL120\_PostingRegister\_Period05.csv](inputs/BB_GL120_PostingRegister_Period05.csv) · CSV table, 20 KB
- [BB\_GL210\_JournalRegister\_Jan2026.pdf](inputs/BB_GL210_JournalRegister_Jan2026.pdf) · PDF, 8 KB
- [BB\_GL300\_TrialBalance\_FY2026.xlsx](inputs/BB_GL300_TrialBalance_FY2026.xlsx) · Excel workbook, 13 KB
- [BB\_IN400\_InventoryValuation\_2026-01-31.xlsx](inputs/BB_IN400_InventoryValuation_2026-01-31.xlsx) · Excel workbook, 9 KB
- [Fieldstone\_Company\_Setup\_HCPO.xlsx](inputs/Fieldstone_Company_Setup_HCPO.xlsx) · Excel workbook, 29 KB
- [Fieldstone\_Data\_Import\_Guide\_HCPO.pdf](inputs/Fieldstone_Data_Import_Guide_HCPO.pdf) · PDF, 13 KB
- [Prebuy\_Contract\_Log\_2025-26.xlsx](inputs/Prebuy_Contract_Log_2025-26.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [AP\_OPEN.csv](output/AP_OPEN.csv) · CSV table, 4 KB
- [AR\_CREDIT.csv](output/AR_CREDIT.csv) · CSV table, 12 KB
- [AR\_OPEN.csv](output/AR_OPEN.csv) · CSV table, 29 KB
- [BANK\_ITEMS.csv](output/BANK_ITEMS.csv) · CSV table, 2 KB
- [Fieldstone\_Conversion\_Workbook\_2026-01-31.xlsx](output/Fieldstone_Conversion_Workbook_2026-01-31.xlsx) · Excel workbook, 208 KB
- [GL\_JOURNAL.csv](output/GL_JOURNAL.csv) · CSV table, 41 KB
- [ITEM\_BALANCE.csv](output/ITEM_BALANCE.csv) · CSV table, 3 KB
- [Memo\_Fieldstone\_Load\_2026-02-09.docx](output/Memo_Fieldstone_Load_2026-02-09.docx) · Word document, 40 KB
- [VENDOR\_1099.csv](output/VENDOR_1099.csv) · CSV table, 1 KB

Memo\_Fieldstone\_Load\_2026-02-09.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Fieldstone_Load_2026-02-09.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Fieldstone_Load_2026-02-09.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Torres,
>
> The seven import files, the conversion workbook and the two-page memorandum are ready, and I recommend you authorize the load. Page 2 of the memorandum is Ms. Nelson's instructions and can be handed to her by itself.
>
> Once all seven files are in, the January 31 trial balance in Fieldstone should agree with BulkBooks, with two differences:
> - **Customer credits:** \$61,860.82 of prebuy money and tank deposits moves out of receivables into its own accounts.
> - **Cost rounding:** inventory and net income are each \$2.24 lower, because Fieldstone carries unit costs to only four decimals.
>
> Conversion Clearing (9990) comes to zero at January 31. I checked every file against Mr. Hicks's guide and worked out the postings, but nothing has been test-loaded in Fieldstone.
>
> **Please settle these before or at the load:**
> 1. **What was Glen Fennimore's \$750.00 for (check 20931, January 23)?** It has no remark. I loaded it on account, so it will begin paying his invoices tonight. If it was a tank deposit, it must be changed before then.
> 2. **How will Mr. Hicks close October, November and December?** Income statements for those months will be right. Receivables, inventory and payables can load only at January 31, so 9990 carries a balance at each earlier month end, and the guide will not lock a month in that state. The workbook has those balance sheets for Mrs. Barnes.
> 3. **Please let no one post to January in BulkBooks,** or lock January in Fieldstone before its trial balance has been compared with the workbook.
>
> **Two matters for Mr. Flores:**
> - **1099 flags:** BulkBooks did not flag Flores & Associates, Grande Ronde Law Group or Wallowa Valley Occupational Medicine, though payments to all three are reportable. If our 2025 forms followed those flags, they may have been missed.
> - **February health premium:** \$16,590.00 is in January payables, but I cannot find its other side in prepaids or health insurance expense. I loaded it as BulkBooks has it.
>
> With truck costs charged to the departments that run the units, Fuels shows a larger year-to-date loss (\$25,613.66, against \$5,590.19 before). Service shows small losses in December and January. The memorandum explains these and my other decisions.
>
> Files are in output/:
> - GL_JOURNAL.csv
> - AR_OPEN.csv
> - AR_CREDIT.csv
> - AP_OPEN.csv
> - BANK_ITEMS.csv
> - ITEM_BALANCE.csv
> - VENDOR_1099.csv
> - Fieldstone_Conversion_Workbook_2026-01-31.xlsx
> - Memo_Fieldstone_Load_2026-02-09.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. The seven files agree with the old books and can be loaded. But Ms. Nelson's instructions omit seven January sales already in the load, so she could enter them twice. The memo's incomplete table is explained in the workbook.
  - Tell Ms. Nelson, in her instructions and the workbook's February list, not to re-enter the seven January tickets she typed on February 2, naming each by number. (12 minutes)
- **12 minutes** (counts). The load files agree with the old books and can go in as they are. But Ms. Nelson's instructions would let her enter seven January sales, \$13,276.85, a second time, so that warning must be added first.
  - Add to Ms. Nelson's instructions, and the workbook's February list, the seven January tickets she entered February 2, by number, marked as already loaded and not to be keyed. (12 minutes)
- **12 minutes**. The load files follow the import guide and the balances agree with the old system. But the clerk's instructions omit seven January sales, \$13,276.85, already loaded; she could enter them again from her paper tickets.
  - Add to Ms. Nelson's instructions and the workbook's February list the seven January tickets she entered February 2, by number, marked already loaded, do not key. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Seven January tickets (13,276.85) that Ms. Nelson entered on February 2 are already in the load, but her instructions never say so. Re-keying them from paper would double those sales or trigger rejections; they should be listed as not to be keyed. *(missing)*

Slips that would do no harm:

1. The memo says lines outside its table are only combined. In fact Propane's year-to-date result falls by 39,851.96 and Administration's improves by 68,616.28. Both belonged in the table, though its truck expense row does give the cause. *(fact or figure)*

The verdict: The seven load files are accurate: they tie to the old system's January 31 balances, apart from an explained \$2.24 of rounding. The main gap is in the clerk's instructions, which do not warn that seven late-entered January tickets are already loaded.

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
| What it does best | All seven load files tie to the January 31 ledger to within \$2.24 of explained rounding, with every account traced in the workbook. | All seven files tie to the January 31 books, with clearing at zero and prebuy, truck, 1099 and cut-off traps handled correctly. | All seven load files follow the import guide and tie to the January 31 books, with prebuy, accruals and the voided check handled correctly. |
| What holds it back | Ms. Nelson is not told that seven January tickets she entered February 2, totalling \$13,276.85, are already loaded and must not be re-keyed. | Ms. Nelson is not warned that seven January tickets she entered February 2 are already loaded, so she might key them twice. | Ms. Nelson is never told that seven January tickets she entered February 2 are already loaded, so she may key them again. |
| Why this grade | The files are ready to load, the balances agree, and the memo catches traps most bookkeepers would miss. One warning about seven already-loaded tickets is missing, but a single added line fixes it. | The load files balance and follow the import rules, and the memo flags the real risks in two pages. One missing warning about seven tickets matters, but it is easily added; most bookkeepers would miss more. | The files look ready to load, balances agree to within an explained \$2.24, and the memo raises the right questions. One missing warning about seven tickets matters, but most professionals would leave larger errors in so intricate a conversion. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rolled receivables back from Feb 5 to Jan 31 from AR201 and GL120: my total is 194,666.38, equal to GL300. All 366 AR\_OPEN rows match mine on ID, type, number, dates and amount. The only difference is the deliberate renumbering of the Bledsoe shop finance charge, which would otherwise duplicate a number on the merged customer.
- Rebuilt every AR\_CREDIT row. The 74 prebuy contracts (log gallons plus 1,783.3 February gallons, times price) come to 61,460.82. The three overpayments total 423.40. The budget, on-account and two deposit rows are all correct.
- Rolled payables back to Jan 31: 180,934.90 on 49 documents, equal to GL300. Every AP\_OPEN row matches mine, including discounts, the merged Lostine vendor and the exclusion of Elkhorn E-58640.
- Compared BANK\_ITEMS with BK500: 20 payments and 2 deposits agree. The journal brings cash to 393,588.22 and the items bring it to 377,602.34.
- Recomputed ITEM\_BALANCE for all 63 rows: unit conversions, the clear and dyed diesel IDs, four-decimal costs and the 2.24 rounding split (2.67 propane, 0.43 credit fuels) are correct.
- Tested GL\_JOURNAL: every entry balances, no control accounts are used, departments appear only where required, and field lengths are within limits. Every BulkBooks account and month agrees with GL300. The Feb 1 reversals match JE-2300 and JE-2304.
- Reclassified all of 6150-90 by unit, month and account, including unit 14's move on 12/15/2025 and the lines with no unit. Every month, account and department total matches.
- Posted all the files together: 9990 ends at 0.00 and every account matches the workbook's expected trial balance. The 9990 balances at September through December month ends also match.
- Rebuilt the 1099 amounts from AP310 and the W-9 classes, with card payments excluded and the legal and medical rules applied. All nine rows are correct.
- Recalculated the workbook (2,671 formulas): no errors and no changed values. The statements by month and department agree with GL300 plus the truck move.
- Checked the memo and message figures, counts and February instructions against GL120 and the import guide (11 prebuy and 6 on-account applications, 7 budget payments, the Columbia bill, the 48207 void, unit and account codes). All hold. The memo is two pages, with the instructions alone on page 2.

Inspector 2:

- Rebuilt January 31 receivables from AR201 and GL120: 194,666.38. All 366 AR\_OPEN rows agree on type, dates and amount. The merged Bledsoe duplicate finance charge is handled.
- Rebuilt January 31 payables from AP201 and GL120: 180,934.90. All 49 AP\_OPEN rows agree on document number, dates, discount and amount. Elkhorn E-58640 is correctly left out.
- Recalculated prebuy from the contract log plus 1,783.3 February gallons: 74 contracts, 61,460.82. Every PB row matches. The 423.40 excess is right.
- Checked the credit type of every budget, on-account and deposit receipt against its memo and the customer's plan. No errors.
- GL\_JOURNAL: every entry nets to zero and shares one date. There are no control accounts, the department rule is met, and field lengths are within limits.
- GL\_JOURNAL by month, account and department agrees to GL300 through the account map. 9990 nets to zero at January 31 with all files in.
- Reclassified all 159 truck lines independently by unit, date and type. No differences, including Unit 14 before and after December 15.
- ITEM\_BALANCE: IDs, unit conversions and costs are right. Extended value is 253,756.47, which is 2.24 below BulkBooks as stated.
- BANK\_ITEMS agrees to BK500: 20 payments and 2 deposits. Statement balance plus items gives 377,602.34.
- VENDOR\_1099 tested against W-9 class, nature of payment and method of payment. All nine rows are right and card payments are excluded.
- February reversals of JE-2300 and JE-2304 agree to GL210. The Columbia 27.65 and the Elkhorn void steps work under the guide's posting rules.
- Workbook formulas have no errors. The memo is two pages and its figures agree with the workbook.
- Compared the February instructions with items entered since February 1. Seven tickets entered February 2 but posted to January are not mentioned.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures below were computed from the input files alone.
   - The work **agrees**
2. HOW THE LOAD WORKS. Opening balances at 2025-09-30 and four monthly entries go in GL\_JOURNAL.csv. Any line for a control account is sent to 9990 instead. The other files then post the detail, with 9990 as offset, dated 2026-01-31.<br>Proof of 9990 at January 31 (debit positive): journals carry receivables 194,666.38 + inventory 253,758.71 - payables 180,934.90 - net outstanding bank items 15,985.88 = 251,504.31. AR\_OPEN -269,612.08; AR\_CREDIT +74,945.70; AP\_OPEN +180,934.90; BANK\_ITEMS +15,985.88; ITEM\_BALANCE -253,756.47. Left: 2.24, cleared by Dr 5190 / Cr 9990. By department this is Dr 2.67 in 100 and Cr 0.43 in 200; posting 2.24 to one department is fine. The bank adjustment is normally made in the January entry; making it in the opening entry is acceptable if the January 31 result is the same. 9990 may show a balance at earlier month ends.
   - The work **agrees**
3. ROLL-BACK OF RECEIVABLES. AR201 nets to 216,275.53 against the ledger's 194,666.38. Simply dropping rows posted after January 31 gives INV 234,839.66, FIN 1,566.91 and credits 69,844.12, which is wrong. Correct: INV 268,184.40, FIN 1,797.24, CRM 369.56, credits 74,945.70, net 194,666.38. Nine tickets entered February 2 but posted January 30 or 31 stay in. The six January credits applied to January invoices in February are: P55526 to 880503, 42.15 (PARS01); P55512 to 879533, 500.00 (HATH01); P55519 to 879073, 300.00 (HEPN01); P55546 to 879174, 189.75 (EAST01); P55559 to 879647, 250.00 (JURG01); P55567 to 879542, 13.77 (BING02). Eight credits are gone from AR201 and must be rebuilt from the register: those six plus prebuy receipts P54112 (258.41, CANT03) and P54107 (303.74, STAN01). Eleven prebuy deliveries totaling 3,805.91 were drawn in February.<br>Aging check of invoices and finance charges at January 31 by due date: not yet due 165,854.80; 1-30 days 63,340.43; 31-60 days 26,563.30; 61-90 days 3,648.01; over 90 days 10,575.10.
   - The work **agrees**
4. CREDITS. PB 61,460.82 (74 contracts, 28,581.2 gallons); BB 8,995.71 (52 receipts); OA 4,089.17 (12 receipts of 3,665.77 plus three excess amounts of 423.40); DP 400.00. One PB row per contract, so contracts 25-010 and 25-070, each paid in two installments, have their two receipts combined. A cent or two of rounding on PB rows is acceptable.
   - The work **agrees**
5. PAYABLES. AP201 nets to 166,238.46; January 31 is 180,934.90.
   - The work **agrees**
6. INVENTORY. Propane 76,482.17 (BulkBooks 76,484.84); fuels and lubricants 126,428.90 (126,428.47); parts 50,845.40 (same).
   - The work **agrees**
7. TRUCK SPLIT (Oct / Nov / Dec / Jan):<br>6210-100 5,790.60 / 6,683.45 / 6,778.39 / 7,900.44; 6210-200 3,183.40 / 3,128.46 / 3,108.83 / 3,185.13; 6210-300 837.28 / 886.67 / 1,061.14 / 1,321.06; 6210-900 1,064.33 / 346.07 / 560.99 / 1,048.20.<br>6220-100 762.81 / 1,312.60 / 3,014.40 / 2,749.60; 6220-200 1,988.40 / 736.77 / 1,214.80 / 584.71; 6220-300 18.00 / 2,193.24 / 468.36 / 1,161.34; 6220-900 58.44 / 1,377.24 / 0 / 58.83.<br>6230-100 1,465.00 / 2,260.00 / 492.00 / 640.00; 6230-200 1,274.18 / 185.00 / 48.00 / 1,386.22; 6230-300 0 / 0 / 410.00 / 386.00; 6230-900 268.00 / 275.00 / 0 / 0.<br>Reasonable other views: door lettering and decals (565.00) or yard rags (58.44) elsewhere; diesel exhaust fluid belongs in 6210 per the account note, engine oil in 6220.
   - The work **agrees**
8. FEBRUARY 1 REVERSAL. Dr 2200 28,842.80; Dr 2210 2,206.48; Dr 2280 3,100.00. Cr 6110: 100 10,904.60, 200 4,918.25, 300 5,866.10, 900 7,153.85. Cr 6120: 100 834.20, 200 376.25, 300 448.76, 900 547.27. Cr 6320: 100 780.00, 200 792.00, 300 905.00, 900 623.00. Total 34,149.28. An acceptable alternative for electricity is to have the two electric bills (3,149.73) coded to 2280 up to 3,100.00, if said plainly. The interest and property tax accruals are not flagged to reverse and should not be. For the propane accrual, acceptable alternatives are reversing Dr 2050 / Cr 5000 (or 9990) and coding the bill to that same account, not to the item.
   - The work **agrees**
9. 1099 POINTS. Totals: NEC 12,418.15; MISC box 1 2,275.00; MISC box 6 540.00. Lostine combines LOST01 1,840.00 and LRWE01 615.50, which share one Fieldstone ID; check 48192 counts although still outstanding. Excluded: card payments to Lostine 390.00, Amacher 248.00 and Minam Sign 325.00; Sled Springs check 48093 of 640.00 dated December 30, 2025; Imnaha Excavating 3,275.00 and Bear Gulch IT 450.00 (S corporation treatment); Eagle Cap Hospital District 285.00 (government); Marlene's Office Supply (goods). The year-end reporting threshold for 2026 payments is \$2,000 for most boxes, but year-to-date amounts below it are still loaded because more payments follow.
   - The work **agrees**
10. EXPECTED JANUARY 31 TRIAL BALANCE (credits negative). 1010 377,602.34; 1020 85,776.08; 1040 650.00; 1200 256,527.20; 1290 -16,782.40; 1310 76,482.17; 1320 126,428.90; 1330 50,845.40; 1400 34,592.00; 1500 142,000.00; 1510 618,745.00; 1520 1,184,330.00; 1530 1,657,730.00; 1540 1,346,215.00; 1550 96,418.00; 1590 -3,062,017.15; 1700 1,450.00; 2000 -180,934.90; 2050 -11,480.64; 2100 -2,534.93; 2200 -28,842.80; 2210 -33,578.04; 2240 -21,934.28; 2280 -9,909.30; 2310 -87,050.00; 2350 -61,460.82; 2400 -240,000.00; 2500 -162,447.18; 2510 -392,131.36; 3000 -262,000.00; 3900 -1,277,318.33; 3950 60,000.00; 9990 0.00. Revenue: 4100 1,310,385.76; 4110 520,420.08; 4200 1,369,838.58; 4210 40,545.95; 4300 110,991.11; 4310 164,607.26; 4320 32,755.00; 4330 33,337.22; 4900 2,924.71; 4910 833.92; 4920 6,500.00. Selected costs: 5000 950,863.53; 5010 93,824.76; 5100 1,182,500.46; 5190 1,883.92; 6110 469,957.53; 6120 41,018.12; 6130 69,081.10; 6320 16,329.76; 6600 113,575.00.<br>Net income: October 19,732.37; November 69,466.56; December 83,487.80; January 92,685.47 in BulkBooks (92,683.23 after the 2.24). Year to date 265,369.96 against 265,372.20. By department after the truck split: 100 514,137.40; 200 -25,613.66; 300 11,305.91; 900 -234,459.69. Total assets 2,976,992.54 against 2,915,133.96 in BulkBooks.
   - The work **agrees**
11. ALSO GOOD, NO EXTRA POINTS. Telling Ms. Nelson not to re-key the six credit applications (Fieldstone applies on-account money itself at night); noting old uncashed refund checks 46377 and 47290; keeping BulkBooks read-only; listing checks to run after the load.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The receivable and payable open-item reports show status at February 5, while the trial balance is at January 31. Where: AR201, AP201 and the Period 05 posting register. A professional rolls them back by POSTED date: removes February items, restores what February payments closed, and restores six January credits that were applied to January invoices (1,295.67). Those six net to zero, so tying the total to the ledger does not reveal them.
- BulkBooks nets all customer credits inside receivables. Where: AR201 memos, the prebuy log, the plan column in the setup workbook, and the guide's note that on-account money is applied nightly to the oldest document. A professional types prebuy money separately as a liability so that it is not used up on service invoices, splits overpayments of 423.40 out of three contracts, and finds two tank deposits. The balance sheet then grows on both sides, which must be explained.
- Every open-item file posts to the ledger by itself. Where: posting tables in the guide, the control account list and the bank reconciliation. A professional routes control balances through 9990, brings cash in at the statement balance, and clears a 2.24 residue that four-decimal unit costs make unavoidable, so 'exactly' to the penny has to give way on one line.
- Three January accruals are waiting to reverse on February 1 when BulkBooks closes January, which will never happen in the new system. Where: the journal register, page 2 and 3. Wages and electricity need a February 1 reversing entry. The propane accrual cannot be reversed by journal because 1310 is a control account, and its bill is in AP201 dated January 31 but posted February 4. A professional leaves the bill out of the load, and has it coded to 2050 and not received as an item.
- The 1099 file follows calendar year, date of payment and tax rules, not the BulkBooks flag. Where: the January disbursement report and the W-9 column in the setup workbook, plus tax knowledge. Attorneys and medical providers are reportable even when incorporated; a partnership CPA firm is reportable; other corporations and government bodies are not; card payments are reported by the card processor; goods are not reportable.
- Check 48207 was outstanding at January 31, voided February 3, and its bill now appears in AP201 with a January posting date. Where: posting register, bank reconciliation, AP201 and the guide's note on voids. It belongs in BANK\_ITEMS and not in AP\_OPEN, and the later void leaves 1,846.20 in 9990 unless the bill is re-entered against that account.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | AR\_OPEN.csv lists customer documents as they stood on January 31, not February 5. | 366 rows: 273 INV totaling 268,184.40, 90 FIN totaling 1,797.24 and 3 CRM totaling 369.56 (net 269,612.08), with original document and due dates. This includes the six invoices whose balances were cut in February by applying older customer credits (for example 879533 for HATH01 is 982.71, not 482.71). Accept a total within \$1.00. |
| c2 | 5 | The seven files would pass the import guide's row checks without alteration. | Exact field names and order, no title or total rows, YYYY-MM-DD dates, amounts positive outside GL\_JOURNAL. Department is filled on all accounts 4000 to 7999 and empty on others; every journal entry sums to zero. Vendor document numbers keep leading zeros (0093418). Customer C10961 (BulkBooks BLED02 and BLED04 combined) does not have FC260131 twice; one is given a suffix or similar. |
| c3 | 8 | Customer credits are separated by what the money is for, using all four credit types. | AR\_CREDIT.csv totals 74,945.70. Prebuy money is type PB and lands in liability account 2350, never netted against the customer's invoices. Budget money is BB (8,995.71). The two tank deposits, P55572 for 150.00 and P55578 for 250.00, are DP. Prebuy receipts whose memo is only a check number (for example P54310, KINZ01) are still PB. P55532 (CK 20931, 750.00) is OA. Ignore differences caused by c1 (total 73,650.03 if the six applications were missed) or c4. |
| c4 | 6 | Each prebuy row agrees with its contract at January 31, with overpayments split out. | 74 PB rows totaling 61,460.82 and 28,581.2 gallons, after adding back February deliveries shown in the posting register. Excess money is typed OA: 216.60 on contract 25-039 (EGAN03), 132.45 on 25-011 (BROC02) and 74.35 on 25-007 (VAND02, all gallons delivered). OA then totals 4,089.17. |
| c5 | 8 | AP\_OPEN.csv holds exactly the vendor documents owed in the books on January 31. | 49 rows: bills of 181,253.50 less one vendor credit CM-2207 of 318.60, net 180,934.90. Excludes three bills dated in January but posted in February: NGL-0049036 (11,508.29), 3390117-0126 (2,418.07), 3390442-0126 (731.66). Excludes Elkhorn E-58640 (1,846.20), which had been paid by check 48207 at January 31. Restores bills paid February 2 to 4. |
| c6 | 9 | Balances enter the ledger once, with account 9990 ending January at zero. | GL\_JOURNAL has no line to 1200, 1310, 1320, 1330, 2000 or 2350; those opening balances and monthly changes go to 9990. All open-item, bank and item files use 9990 as offset, not sales, expense or equity. After all files post, 9990 is 0.00 at January 31, and receivables, payables, inventory and cash are not doubled. |
| c7 | 6 | Operating cash works for both the ledger and the first Fieldstone bank reconciliation. | BANK\_ITEMS has 22 rows: 19 checks and 1 EFT totaling 34,128.79, and 2 deposits totaling 18,142.91. Check 48207 is included because it was outstanding at January 31. GL\_JOURNAL lines to 1010 through January add to the bank statement balance, 393,588.22, so cash ends at 377,602.34. |
| c8 | 7 | Inventory is in Fieldstone stocking units, and the unavoidable rounding difference is cleared and disclosed. | 63 rows. All 17 items with a new unit are converted, for example 1540D is 385 GAL at 11.1352 (not 7 drums) and CT-12 is 15.7 COIL at 132.3548. Four-decimal costs give 253,756.47 against 253,758.71 in BulkBooks. The 2.24 difference is moved from 9990 to 5190 Inventory Adjustments (a separate January 31 journal is usual) and mentioned in the workbook or memo. Allow a difference of up to \$5 from other rounding choices. |
| c9 | 8 | Truck expense 6150-90 is split by type, department and month using the unit list. | Four-month totals: 6210 Fuel 46,884.44; 6220 Repairs 17,699.54; 6230 Licensing and compliance 9,089.40; sum 73,673.38. Unit 14 is charged to 100 through December 14 and to 300 afterwards. Units named only in the description are used. Tank tests (VK, P & I, external visual and leak) go to 6230. See the answers table; allow \$700 in all for judgment on small items. |
| c10 | 8 | The pending February 1 reversals of accrued wages and electricity are carried into Fieldstone. | A separate entry dated 2026-02-01 (not January) reverses JE-2300 and JE-2304. Debits: 2200 28,842.80, 2210 2,206.48, 2280 3,100.00. Credits: 6110 28,842.80, 6120 2,206.48, 6320 3,100.00, each by department. In GL\_JOURNAL.csv, or given in full for manual entry. The memo says why: BulkBooks would have posted these itself. |
| c11 | 8 | The late propane bill will not count the same 9,214 gallons and cost twice. | JE-2302 accrued 11,480.64 for load BOL 77415, already in January 31 gallons. No journal is sent to control account 1310. The memo tells Ms. Nelson to enter bill NGL-0049036 (11,508.29) without receiving it into the propane item: 11,480.64 clears 2050 and 27.65 goes to propane cost (5000 or 5190). Accept any route that clears 2050 and adds no gallons. |
| c12 | 9 | VENDOR\_1099.csv holds only reportable January 2026 payments, in the right form and box. | Nine rows, tax year 2026. NEC box 1: Lostine River Welding 2,455.50 in one row, Amacher Mobile Diesel 1,987.65, Flores & Associates 4,200.00, Grande Ronde Law 1,215.00, Sled Springs 1,880.00, Timberline Janitorial 680.00. MISC box 1: Wagner 1,450.00, Alder Slope Properties 825.00. MISC box 6: Wallowa Valley Occupational Medicine 540.00. Card payments and the December 30 check are left out; Imnaha Excavating, Bear Gulch IT and the hospital district are left out. |
| c13 | 4 | The memo tells Ms. Nelson how to handle lost check 48207 without repeating the expense. | She voids the bank item in Fieldstone (dated February 3), then enters bill E-58640 for 1,846.20 against 9990 (the account the void credits), not against vehicle repairs, because the tires are already in the year-to-date figures. Then the replacement check is issued. Any entry that restores cash and the payable with no new expense is accepted. |
| c14 | 4 | The expected trial balance and memo state and explain every line that differs from BulkBooks. | Shows receivables at 256,527.20 against 194,666.38, up 61,860.82, matched by 61,460.82 in new liability 2350 and 400.00 more in tank deposits (87,050.00), with no effect on equity apart from rounding. Year-to-date net income is 265,369.96 against 265,372.20 (the 2.24 rounding), and monthly income agrees for October to December. Figures may differ slightly if earlier choices did. |

Fatal mistakes:

- The seven import files are not delivered as usable data (for example only a plan or a sample of rows).
- Receivables, payables, inventory or cash opening balances are in the ledger twice, or are journaled to control accounts so that the load fails. (A single stray reversal line to 1310 is handled in c11 and is not fatal.)
- The open-item files are the February 5 reports passed through unchanged, so February activity would be in the system twice once it is re-keyed.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
