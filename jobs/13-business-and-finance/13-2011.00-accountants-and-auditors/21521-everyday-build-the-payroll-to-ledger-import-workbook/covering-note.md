Hi Kai,

The workbook, the 10/2 import file and Barbara's procedure are done. The 10/2 entry ties to the penny to Stratwell's summary: gross, deductions, taxes, net and all three draws. It has 56 lines, with debits and credits of $337,475.73 each.

I tested the workbook with a new code, a new cost center, a partial paste, last payday's totals and a mock 10/16 payroll. Each bad one turned the banner red and switched off the import rows. I ran it in LibreOffice rather than Excel, and I couldn't test the file in LedgerLine. The first real test is **Validate**, which loads nothing if a line fails.

**For Maxine to confirm (neither affects 10/2):**
1. Should a pay advance we issue (ADP) go to 1250? Your notes don't cover it, so I used the account where repayments go.
2. Should 401(k) catch-up (4CU) go to 2150? I put it with the other 401(k) money. Both rows are marked orange on the Mapping tab.

**What she'll notice on 10/2 compared with 9/18:**
- **Route commissions:** 5314 appears for the first time, at $4,152.54. Regent's entry had nothing there.
- **Union dues:** $1,713.69 goes to 2145, because this is the first check of the month.
- **Accounts no longer used:** nothing goes to 2121–2126 or 2140, per your notes.

**My choices:**
- **Reimbursements:** mileage, tools and phone follow the person's home department. On 10/2, home and charged are the same for all of them.
- **Union pension:** if it turns up on someone outside the two route departments, the workbook stops instead of picking an account.
- **Batch support:** the procedure has Barbara attach PDFs, not the workbook or the export. Those show pay by employee number, and your notes keep employee numbers out of the GL.

Before 10/16, someone should check that Barbara has rights to import and post to batch in LedgerLine.

Good luck tomorrow!

Files are in output/:
- Payroll_to_GL_PR100226.xlsx
- PR100226.csv
- Payroll_to_GL_Procedure.docx
