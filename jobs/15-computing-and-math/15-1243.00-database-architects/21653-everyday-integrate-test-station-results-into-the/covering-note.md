Terrence,

The script and the mapping workbook are ready, but **the script has not yet run on SQL Server**. I had no working instance, so Earl's run in CORVANE_TEST will be the first. If it raises an error there, send it back to me before CORVANE.

I ran the script's statements on PostgreSQL through a translator, with stand-ins for the Corvane procedures and the linked server. The output matches the workbook line by line. Repeat runs, forced failures, late syncs and voided tests also behaved as decided. That checks the logic, but not SQL Server syntax, permissions or the LTSRV connection.

**Expected result, July 6 to 10**

| Outcome | Unit results |
|---|---|
| Accepted | 221 |
| On hold | 5 |
| Rejected | 5 |
| Exceptions | 16 |
| Skipped under the decisions | 53 |
| **Total** | **300** |

**For Earl**
- **First load:** run `EXEC usr.luma_load @start_dt = '2026-07-06', @end_dt = '2026-07-10 18:10';` before turning on the job. Without the 18:10, nine units from a session still open at the extract will probably load too.
- **Test data:** CORVANE_TEST needs the July 10 data for these serials. Any shipped since then will show as SERIAL_CLOSED. The comparison queries are on the Summary sheet.

**For Jacqueline and Jeanette, before anything more ships**
- **Five cords to pull now:** these are on WO00048231 (70-4412-03), due July 14. They passed LumaTest but miss the customer's spec: HF262700214, 219, 232, 237 and 246.
- **Retyped results can override a hold:** Corvane goes by the latest inspection time. If someone typed in an "accepted" timed after the test, it outranks our hold. Check those five by hand after the first load.
- **Exceptions do not block shipping:** nothing is sent for them, so Corvane will not stop those serials. Shipping should check the exception list before picking.
- **70-4518-01 has no active spec:** all six units on WO00048244, also due July 14, stay exceptions until Quality enters one. They then send on the next run.
- **Three cords need a retest:** HF262700164, 166 and 167 on WO00048219 were tested at 1550 nm only.

The script stays inside chapter 7. The calls I made beyond the July 9 decisions are in its header. The main one is that an exception closes if its test is voided in LumaTest.

Files are in output/:
- LumaTest_to_Corvane.sql
- LumaTest_to_Corvane_mapping.xlsx
