Dwight,

The documentation and the data dictionary are ready. The documentation is a Word file of 13 pages, with the ERD on one 11x17 page. The dictionary covers all 16 tables and both views, 191 columns in total. Nothing in the database was touched.

**Read this before you forward it.** Jin and Janice get the same copy, and it says plainly where the mart is wrong today. I'd show Denise first.

- **Receipts are incomplete.** 3,376 of 24,845 received lots are missing from the receipts table. A March 2025 change meant to drop voided inspections also drops every lot QC didn't inspect. One of Janice's two lots is missing for this reason. Settlements are not affected.
- **Receipt times are stored in UTC.** Evening trucks carry the next day's date, and 99.4% of lots are marked late. Alexander's late-truck report can't be built from the mart.
- **The commission % in the view Jin planned to use can be wrong.** It can show the new contract's rate instead of the one charged. The documentation gives him the right source.
- **Barbara's peso complaint is explained.** The load uses the exchange rate from the banking day before.
- **The Grower Returns report won't match the ledger by month** when a lot has been restated. Section 6 gives Janice both sets of figures she asked for.
- **Load failures can go unnoticed.** A failed fact load can still report success, and the failure emails go only to Priya's address. Having someone watch her mailbox would cover the emails without touching the database.

In Janice's two traces, every dollar amount agrees to the statements. The peso amounts don't, and the reason is explained.

**Please check:**
1. **Who approves settlements?** Barbara told you Denise signs off on every one. Denise said that since August 1 she approves only those over $25,000, plus all restatements. I used Denise's version, and both statements fit it.
2. **What does Janice mean by "as they stand today"?** I took it as the current amounts for lots first settled in that month. She should confirm.
3. **Can you run two lookups?** Nine load runs never finished, and two settlements have a version 3 but no version 2. Your export doesn't show which ones. Sections 4 and 6 say how to find them.

I couldn't run the sample SQL on your server. I checked the main report queries against the rows for the two lots, so Jin should test them before relying on the results. Tax IDs, bank accounts and grower contact details are left out of the dictionary.

Files are in output/:
- Grower_Mart_Documentation.docx
- Grower_Mart_Data_Dictionary.xlsx
