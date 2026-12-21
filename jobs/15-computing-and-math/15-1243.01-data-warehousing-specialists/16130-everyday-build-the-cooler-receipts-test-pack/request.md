**MEMO**

**To:** Lucas Freeman, Data Warehouse QA
**From:** Samantha Romero, Data Warehouse Manager
**Date:** Thursday, November 12, 2026
**Re:** Test pack for DW-412, cooler receipts

Hi Lucas,

Kyle's cooler receipts load lands in TEST on Tuesday the 17th, and I'd like the test pack sitting there waiting for it. So write it from the spec, not from his code. You won't have anything to run it against yet, and that's fine.

Three things please:

1. **Test plan, in Word.** Unit tests for each of the three steps, then integration: the full nightly chain, two nights back to back, and a rerun. Put the case list in there with the expected results. Nancy Perry signs it for Receiving and she doesn't read SQL, so keep the plan in plain English.
2. **Test files for the unit cases.** CSVs in the real feed layouts, small, made up for the purpose.
3. **The SQL scripts** that run the cases and log pass or fail through Olga's qa helper.

For the two-night run, use the November 3 and 4 extracts as they are (real nights, names and phones scrambled). Work out the expected numbers from the spec ahead of time and put them in the scripts: row counts per step, rejects by code, customer rows, and the summary totals, after each night.

Zip it all up laid out the way it'll sit in /dw/test/packs/DW-412. Olga will drop it on the server and Kyle will run it Tuesday morning, hopefully without having to call you, so include whatever he needs to kick it off in the right order.

Skip performance and security. Olga's doing those separately.

End of day Monday is plenty of time.

Thanks!
Samantha

Attached:
- DW-412_load_spec_v1.2.docx
- cooler_receipts_ddl.sql
- TEST_environment_notes.txt
- TEST_seed_data.xlsx
- CUST_20261103.csv, CUST_20261104.csv
- COOLRCPT_20261103.csv, COOLRCPT_20261104.csv
