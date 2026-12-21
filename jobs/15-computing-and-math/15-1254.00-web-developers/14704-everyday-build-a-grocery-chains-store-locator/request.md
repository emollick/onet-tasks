**WEB-4187: Build the store locator database**

Tolliver Markets, Inc., Asheville, NC

| | |
|---|---|
| Requested by | Jacqueline Dunn, Manager, Web Applications |
| Assigned to | Web Development |
| Priority | High |
| Opened | Fri 11 Dec 2026 |
| Due | Wed 16 Dec 2026, noon |

The new store pages on tollivermarkets.com go live on Friday the 18th, ahead of the Christmas hours. They need a database behind them. The old site had holiday hours typed into page text, and last year eleven stores showed the wrong ones. That will not happen again.

Build that database in SQLite, with the build script and the queries the app will call.

Attached:

- `store_master_2026-12-04.xlsx`: Real Estate's store list, plus department hours
- `pharmacy_hours_export.csv`: pharmacy hours and phone lines
- `holiday_hours_2026-27.xlsx`: Store Operations' final holiday schedule
- `legacy_store_urls.csv`: addresses from the old site that must redirect
- `locator_query_contract.md`: what the pages ask for. Query names, parameters and columns are fixed.
- `WDS-07_published_sqlite_files.docx`: our database standard. Follow all of it.

The source data is final. Load it as it stands. New exports will come in the same layout, and the same script must rebuild from them.

Hand over one zip, `locator-db.zip`, containing:

1. `schema.sql`
2. `build.py`, run as `python build.py --src <folder> --out locator.db`
3. `queries.sql`, all eight queries in the contract
4. `locator.db`, built from the attached files

Thuy Hussain's team drops `locator.db` and `queries.sql` straight into the app, so the names must match exactly. Abebe Cunningham reviews the schema against WDS-07 before release.

No separate documentation. Put what a maintainer needs to know in comments in the files. Close the ticket with a short note giving row counts by table and anything in the sources you had to interpret.
