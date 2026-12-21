Maxine,

The v3 library, the catalog and the memo are ready. The 31 entries are now 20 queries: 5 kept, 14 corrected, 10 merged, 2 retired, and one new one for the incentive plan. Each file runs as saved on the training mart. I also recalculated the main measures separately, and they agreed. **None of the files has been run on the full mart yet.**

**Please read these today; the first two need action tomorrow:**

- **Bank certificates (Kathryn, tomorrow).** The borrowing base query never picked up the November 2025 amendment. Five certificates have come due on the old terms. The corrected base is about 11% lower.
  - **By Friday, June 12:** she should compare the amount drawn with the corrected base. If the loan is over, the excess should be repaid at once. The agreement gives five business days from when the loan went over, not from when anyone noticed, so that time may already have passed. If the loan is over now, or was at any time since December, she should call counsel and the bank that day.
  - **By Thursday, June 18:** the May certificate should be delivered. It is due June 19, but that is Juneteenth, a bank holiday.
  - **If the error is material:** corrected certificates are due within ten business days of her learning of it.
- **Full-mart test (you, tomorrow).** Please have v3 tested on the full mart before anyone switches the report server or sends out a corrected figure.
  - Four weekly reports run Monday, and their layouts and date settings need checking. If that can't be done tomorrow, run Monday's reports on v2.6.
  - Please include Q-120 and Q-170, because Dwight needs both on Monday. The steps are in the memo.
- **Boot claim (Dylan, Monday).** He plans to tell buyers on June 16 that returns have turned and they can drop the claim. May only looks low because customers still have most of their 60 days to bring things back. Nothing here shows that returns have turned.
- **May comp (Dwight, Monday).** It is -2.1% on the training mart, not +17%. Periods 1 to 3 also went out as growth and were declines. His managers were right. The figure he sends should come from the full-mart run.
- **Older period sales reports (Kathryn, by July 7).** Reports sent to executives before March 17 ran about a tenth too high. February and every period of fiscal 2025 come down by 8% to 11%. She needs to decide how far back to restate them before the July 8 reports go out.
- **Incentive statements (Donald, by June 30).** The plan fixes the February version of Q-101 for the whole year, but the quarter 1 statements ran on a later version that read lower for every store. That is why there is a second, frozen net sales query, Q-201. It is the one exception to one query per number.

**Kathryn's choice of Q-101:** I kept it as the net sales query but corrected it. It tied to her ledger because its errors cancel out in May. Correcting it moves single stores by as much as 19% down or 14% up.

**What I need from you:**

1. Can someone confirm Q-201 against a saved copy of the February Q-101? I rebuilt it from the change notes, so please check it before anyone is paid on it.
2. Who can move the Missoula lobby screen to Q-140, and who will keep it current? It runs on old Q-142 and isn't on the report register. Q-140 does not move forward by itself, so its period has to be set after each close, and the screen must read only the CO-OP row. Please leave Q-142 on until then.
3. Is Liam still the owner of his seven queries? He sent no comment and doesn't appear in the run log.

Training mart percentages should carry over to the full data, but its dollars and counts won't. The full-size bank figures in the memo are estimates. I had only the extract of the credit agreement, and I couldn't see the signed certificates or the amount drawn.

**One file is for you only.** I added a workbook you didn't ask for, with an answer to each comment, worded so you can send it back, and the earlier-period figures behind the memo. It shows the bank base, each store's incentive shortfall and the board figures, so please don't put it in the analysts' folder. The library and the catalog are the two to share with them.

Files are in output/:
- query_library_v3/ (20 .sql files)
- query_library_v3_catalog.xlsx
- query_library_v3_memo.docx
- for_Maxine_only_comments_and_backing_figures.xlsx