Lorraine,

Restock 3.0 is ready for Malia to check. I took your copy of supply.db through the three Tuesday steps on Python 3.11, and every CSV is exactly as the programs wrote it. I then worked out the same night separately from the raw files, and all five CSVs and the lot balances matched. I also forced errors partway through each step, and supply.db stayed as it was each time. I couldn't test on Windows or over ODBC, so please have Olivia open her workbook against this copy before Monday.

**Tuesday's results**
- **Lot count:** 123 lots loaded. 8 items differ from the system quantity.
- **Receipts:** all 15 lines loaded.
- **Pick list:** 258 lines, 916 units. Stations are short on 11 items.
- **No count:** Shafter (7) sent none, so it gets nothing. Lamont (5) missed item 5055 and Tehachapi (11) missed 6030.

**For Malia**
- **Epinephrine 1 mg/mL (3041):** none is left that may be issued. The 46 vials on the shelf are inside the 90-day limit and are on the pull list. Aspirin (3020) is the same, with 26 bottles.
- **Ondansetron ODT (3070):** Truxtun has none and gets none. East Niles stays under minimum. Under the new shortage rule the stations with longer drives took all 60.

**Monday, in this order**
1. Back up supply.db. Version 2.4 cannot run on it once the lots are loaded.
2. Put both programs in the folder. "Receive" and "run" refuse to work until the lots are loaded.
3. Count before any deliveries are received, and run load_lots.py on that count.
4. Receive Monday's deliveries.

**What changes from Monday**
- `trace` can't show a PO or received date for lots loaded from the count. That includes this week's deliveries, because 2.4 doesn't keep the lot.
- "stock" now adds up the lots and can't be edited. Any manual correction goes in the "lot" table.

**Where the CR was silent, I chose**
- Receive and the loader reject a quantity that isn't whole issue packs.
- The loader stops if any item is missing from the count sheet, rather than assuming zero. Empty bins need a 0 line, as Jacob and Aaron did.
- If a run fails, it also removes its CSVs, so nobody picks from a run that didn't happen.

The run_log time for 3/10 reads 2026-12-11 because my test machine's clock is wrong. It affects nothing else.

Everything is in output/:
- restock.py
- load_lots.py
- supply.db
- lot_differences.csv
- picklist_2026-03-10.csv
- shorts_2026-03-10.csv
- pull_2026-03-10.csv
- reorder_2026-03-10.csv
