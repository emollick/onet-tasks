Ms. Torres,

The seven import files, the conversion workbook and the two-page memorandum are ready, and I recommend you authorize the load. Page 2 of the memorandum is Ms. Nelson's instructions and can be handed to her by itself.

Once all seven files are in, the January 31 trial balance in Fieldstone should agree with BulkBooks, with two differences:
- **Customer credits:** $61,860.82 of prebuy money and tank deposits moves out of receivables into its own accounts.
- **Cost rounding:** inventory and net income are each $2.24 lower, because Fieldstone carries unit costs to only four decimals.

Conversion Clearing (9990) comes to zero at January 31. I checked every file against Mr. Hicks's guide and worked out the postings, but nothing has been test-loaded in Fieldstone.

**Please settle these before or at the load:**
1. **What was Glen Fennimore's $750.00 for (check 20931, January 23)?** It has no remark. I loaded it on account, so it will begin paying his invoices tonight. If it was a tank deposit, it must be changed before then.
2. **How will Mr. Hicks close October, November and December?** Income statements for those months will be right. Receivables, inventory and payables can load only at January 31, so 9990 carries a balance at each earlier month end, and the guide will not lock a month in that state. The workbook has those balance sheets for Mrs. Barnes.
3. **Please let no one post to January in BulkBooks,** or lock January in Fieldstone before its trial balance has been compared with the workbook.

**Two matters for Mr. Flores:**
- **1099 flags:** BulkBooks did not flag Flores & Associates, Grande Ronde Law Group or Wallowa Valley Occupational Medicine, though payments to all three are reportable. If our 2025 forms followed those flags, they may have been missed.
- **February health premium:** $16,590.00 is in January payables, but I cannot find its other side in prepaids or health insurance expense. I loaded it as BulkBooks has it.

With truck costs charged to the departments that run the units, Fuels shows a larger year-to-date loss ($25,613.66, against $5,590.19 before). Service shows small losses in December and January. The memorandum explains these and my other decisions.

Files are in output/:
- GL_JOURNAL.csv
- AR_OPEN.csv
- AR_CREDIT.csv
- AP_OPEN.csv
- BANK_ITEMS.csv
- ITEM_BALANCE.csv
- VENDOR_1099.csv
- Fieldstone_Conversion_Workbook_2026-01-31.xlsx
- Memo_Fieldstone_Load_2026-02-09.docx
