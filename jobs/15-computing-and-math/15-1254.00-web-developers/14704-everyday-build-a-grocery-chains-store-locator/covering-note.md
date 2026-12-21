**WEB-4187: ready to close. `locator-db.zip` has the four files, and `locator.db` is built from the attached sources.**

**Row counts**

| Table | Rows |
|---|---|
| department | 5 |
| service | 8 |
| store | 76 (70 open, 1 temporarily closed, 2 coming soon, 3 closed) |
| store_department | 289 |
| store_service | 301 |
| weekly_open_period | 2,272 |
| holiday | 6 |
| holiday_chain_rule | 20 |
| holiday_store_rule | 24 |
| legacy_path | 196 |
| build_source | 7 |

**Testing**
- **Queries:** All eight return the contract's columns, and the contract's samples match exactly. I also checked results against a separate reading of the raw sources: every store's hours for Dec 11 to Jan 7, "open now" through the holidays, and every redirect. There were no differences.
- **SQLite version:** I ran the queries on 3.45 and 3.53, read-only. I did not have 3.50, which the web servers run.

**What I interpreted in the sources**
- **Coming soon (204, 206):** Hours, phone and services are TBD, so these stores have a page but no departments or services yet. They will load when an export has them.
- **Departments:** A store has a department only if the sources give hours for it. Stores 57, 161 and 179 therefore show no deli, and 13 stores show no curbside.
- **24-hour stores (31, 116, 134):** On "Close" days they open at 00:00 and shut at the stated time.
- **Dec 26 and Jan 2:** These dates appear only as exceptions for the store department at the three 24-hour stores. Only that department carries the "Reopening" note.
- **Closing times before 5 AM:** These are read as the next day. The only ones in the files are the 1 AM fuel closings at nine stores.
- **Redirects:** The list has 209 lines, and 13 repeat another path in different case, which leaves 196. Closed stores 12 and 52 go to stores 5 and 158. Store 64 has no replacement and goes to `/stores`.
- **"Open now" closing time:** For a pharmacy before lunch, `closes` is 13:30, when lunch starts, not the end of the day.

**For future exports**
- The build stops if two sources disagree, for example a store marked RX = Y with no pharmacy hours, or one date with two holiday names.
- It also stops if the folder holds two versions of the same export, so remove the old one first.

**For Abebe:** Two UNIQUE constraints, on `department.sort_order` and `build_source`, create indexes no query uses. I kept them as data rules under WDS-07 section 1, and `schema.sql` says so.
