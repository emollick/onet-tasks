**Data request DR-2291**
**Opened:** Mon, Jan 12, 2026
**Requester:** Thuy Moreno, Store Operations Analytics, Brannock Markets
**Queue:** Data Science
**Needed by:** Fri, Jan 23, 2026
**Subject:** Clean up the refrigeration work orders, Pittsburgh South

Hey there,

Sergio Jenkins is starting a repeat-failure model for store refrigeration in February, and he needs one clean work order table to build it on. Right now we have two raw exports: MaintLog, the old system, and StoreServe, which replaced it last June. They don't look much alike, and the old one is pretty scruffy.

Could you turn them into a single table for the 42 Pittsburgh South stores, reactive refrigeration work only, opened 2023 through 2025? One row per work order. Sergio wrote up the columns, codes, flags and what to drop in `wo_table_layout.xlsx`, so please stick to that. Tyler Pruitt's email covers the quirks in the exports. Worth reading first.

What I need back:

1. `refrig_work_orders_clean.csv`, the finished table.
2. The script that makes it from the raw files, Python or R, whichever you like. We'll do the other regions later, so it should run start to finish without hand edits.
3. `cleaning_log.xlsx`, with:
   - row counts from raw to final for each system, by drop reason
   - how many rows got each flag
   - which vendor spellings went to which vendor ID
   - the work orders that ended up with no asset ID, with store, raw tag and description. Aisha Garcia's refrigeration team will go through those.

No modeling or charts needed, Sergio's got that part.

Attached:
- `maintlog_wo_export.csv`
- `storeserve_visit_export.csv`
- `refrig_asset_register.xlsx`
- `store_list.csv`
- `wo_table_layout.xlsx`
- `RE_work_order_exports.eml`

Thanks a bunch!
Thuy
