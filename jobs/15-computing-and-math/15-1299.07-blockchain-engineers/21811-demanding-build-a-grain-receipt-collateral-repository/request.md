**From:** Elizabeth Woods, Senior Vice President, Agricultural Collateral, Verdigris Plains Bank, N.A.
**To:** Tunde Ferguson, Blockchain Engineering, West Bottoms Grain Registry, Inc. <t.ferguson@westbottomsregistry.com>
**Cc:** Jacqueline Hill, Collateral Analyst, Verdigris Plains Bank, N.A.
**Date:** August 12, 2026
**Subject:** Collateral data repository under Agreement RS-2026-009

Dear Mr. Ferguson:

Verdigris Plains Bank lends against grain warehouse receipts held on your networks. At present we keep our position by hand from your message feed. Ahead of our examination in September, we ask that the Registry build a single repository which brings together the ledger events from WBR-1 and WBR-2, the elevators' stock records, warehouse licence standing, and our own pledged receipts ledger, which is enclosed with the other files.

From the repository we must be able to obtain our position under the Agreement for any Measurement Date we name, as a statement for that date would have shown it. Each figure must be traceable to the ledger event behind it. Our examiners will wish to see the complete history of every receipt, including each prior holder.

Kindly deliver the following:

1. The repository, as one SQLite database file (.db), with a documented query that takes a Measurement Date and returns the position.
2. The program that builds it, in Python, with brief running instructions. Your staff will run it each month as new extracts and our new ledger arrive. Statements already made must remain reproducible.
3. A workbook (.xlsx) giving, for June 30 and July 31, 2026:
   - eligible bushels and collateral value for each borrower, by grain, and whether Required Coverage was met;
   - a reconciliation to our ledger, listing every receipt on which we differ, with the bushels, the cause, and what is to be done and by whom.
4. A memorandum to me (.docx, no more than five pages) setting out the positions, the reasons our ledger differs, anything else the Bank should know about the receipts it holds, and how the repository is designed, including the choices you made where sources disagree.

Items 1, 3 and 4 will be placed directly in our examination file, so please prepare them for release to the Bank as they stand.

We should be grateful to have everything by August 21. I will rely on the memorandum in deciding whether to call for additional collateral from any borrower, and would ask that it state plainly which borrowers were short and by how much.

Yours sincerely,

Elizabeth Woods
Senior Vice President, Agricultural Collateral
Verdigris Plains Bank, N.A.
