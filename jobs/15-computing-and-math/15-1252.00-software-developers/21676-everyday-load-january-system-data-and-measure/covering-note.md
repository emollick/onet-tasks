Hi Oscar,

January is loaded, and the script, the queries and the January workbook are done. **I can't send mail from here, so the workbook still has to go to Carolyn by end of day Wednesday the 4th.**

**Checks**
- **December:** the script reproduces your December workbook exactly, both before and after loading January.
- **Run twice:** a second January run changed nothing in the database. Re-running an old month after a newer one is also safe, because the later extract's rows are kept.
- **Requirements:** I recalculated all 25 for all three months separately from the raw files, and they match.

**Requirements on January: 14 met, 11 not met**

| Area | Not met |
|---|---|
| Throughput | CAP-01, CAP-03, CAP-07 |
| Nightly stream | BAT-01 to BAT-05 |
| Servers | HST-03, HST-05, HST-08 |

**If Carolyn asks**
- **MERCH_WMS_ORD errors (ERR-02):** this is met for January at 0.039% against a 0.050% limit. It ran at 0.027% before the 17 January upgrade and 0.051% since, so a full month at the new rate would miss.
- **MERCH_WMS_ORD capacity (CAP-03):** the 72,000 an hour rating is from the September load test, before that upgrade.
- **Late stream nights:** the misses on BAT-01 to BAT-03 are the same two nights, 22 and 23 January. The storm load is left in, as you asked.
- **November:** it starts on the 3rd, which the tab says.

**For February**
- Put the three files next to the script and run `python sysdata_load.py 2026-02`.
- If an extract has a route, job or server the database doesn't know, the script stops, names it and loads nothing. You add one line near the top and run it again. I added MERCH_WMS_ORD2 and WAVEDEL that way.
- The script also handles the 8 March clock change. I tested February and March with made-up files.

**In the database**
- Carolyn's list is the table `requirement`. It joins on `interface_id` or `host_name`, and her mixed "growth factor / limit / time" column is split into three.
- If she issues a v4, put it next to the extracts and the script picks it up.
- The January rows in `load_log` show `sysdata_load.py` as the loader and this machine's clock, which reads 11 December 2026. Future runs record your successor's login unless told otherwise.

Good luck with routing, and thanks for the snacks.

Files are in output/:
- sysdata_load.py
- sysdata_queries.sql
- sysdata.db
- sysdata_pull_2026-01.xlsx
