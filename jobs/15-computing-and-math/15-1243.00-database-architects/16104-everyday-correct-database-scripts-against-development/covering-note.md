Heather,

I've corrected the cross-connection control scripts, and they are ready for Roy to run on January 24 without further editing. The review log, DBR-2026-003, is complete. The disposition is "Approved as corrected", so Dakota needs to countersign.

I ran the scripts on PostgreSQL 16 loaded with your 26.0 baseline and a small set of test data, not production volumes. They loaded without error, and the behaviour and access rules I tested match the design note. The rollback returned the schema to the baseline, both with and without the companion script having run.

**The log** has 157 lines: 75 Class 1, 32 Class 2 and 50 Class 3. Of these, 155 are corrected and two are excepted (EX-2025-011 and EX-2025-012). EX-2025-011 covers only storing the next test due date, so I still corrected that column's name and type. The form had 120 rows, so I extended it.

The most serious problems in the submitted scripts were:
- **Fees:** no noncompliance fee would ever have been posted, and the job hid its own errors. The amount was also fixed at $75 for every client.
- **Access:** the application role could delete from every billing table, and the rollback did not undo that. Customer names and phone numbers were open to every login.
- **Search:** the office search was open to SQL injection.

**For Roy**
1. Run `V26_1_003__cross_connection_control.sql` and let it commit.
2. Run `V26_1_003_nt__cross_connection_control.sql` under the deployment login, outside a transaction. It builds the index on `account_charge` (2.9 million rows) without blocking writes.
3. The rollback works only until `CCC_NC` rates are loaded or fees are posted. After that it stops and changes nothing, because those rows are client billing data. Operations should load rates only after sign-off, as planned.

**For Dakota**
- Failed components are now rows in a new table, `backflow_failed_component`.
- The overdue list is now two views, one with customer contact and one without.
- The nightly jobs keep their names and parameter order, but the parameter names changed. A scheduler entry that passes parameters by name would need updating.

**Please confirm**
1. Is January 12, 2026 the right review date? I used the work order date in the log and the script headers. Change it if you want the actual signing date.
2. For Kelly: should an older PASS test entered late move the due date back? It does now, as the design note is written, and this could matter when clients import test history.
3. For Kelly: should the database enforce the 0.25 to 12.00 inch size range? The standard doesn't require it, so I did not add a check.

Files are in output/:
- V26_1_003__cross_connection_control.sql
- V26_1_003_nt__cross_connection_control.sql
- U26_1_003__cross_connection_control.sql
- DBS-F02_review_log_DBR-2026-003.xlsx
