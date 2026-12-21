Hi Julie,

The updated `perf_results.db` and Steven's workbook are ready. DockLine 4.2.0 can't yet carry Hellgate and Palouse together within the version 3.0 limits. The first sheet says so and can be read without us.

**What it shows**
- **Highest load where every limit holds:** 450 users. Hellgate alone peaked at 440 in October, and the combined peak is 600.
- **Requirements:** 12 of 16 are met.

| Load | Missed | Limit | Measured |
|---|---|---|---|
| 600 users | Manifest build, 95th percentile | 8,000 ms | 9,111 ms |
| 600 users | POD uploads failed | 1.0% | 1.93% |
| 750 users | Manifest build, 95th percentile | 10,000 ms | 15,153 ms |
| 750 users | Rate quote, 95th percentile | 3,125 ms | 3,408 ms |
| 750 users | All transactions failed | 1.0% | 2.18% |

- **Servers:** They are inside their limits at 600. At 750 the database connection pool is all but used up, at 199 of 200, so bigger servers alone may not fix it.
- **Against September at 600 users:** Rate quote is 24% faster and manifest build is 25% slower. POD upload failures went from 1 of 365 to 7 of 362.

**What it can't settle for the 17th**
- **Terminal order:** We have Palouse volume only as one total, and nothing between 450 and 600 users was tested. Steven and Jennifer will need peak users by terminal.
- **How firm the two misses at 600 are:** This was one run with small counts: 10 slow manifest builds where 6 are allowed, and 7 failed uploads where 3 are. The first sheet suggests a rerun with steps at 500 and 550. Please check you're happy with that suggestion before it goes to Steven.

**Choices I made**
- I left out 13:18 to 13:20 in the 450 step, as Tuan's log asks, and said so in the database.
- PR-09 (hourly volume) is met at 600, but I left it out of the "how far each limit holds" question because it is a volume to reach.
- PR-15 is stored as 1.25 with the unit "times PR-01 to PR-08 limit", which is new wording in that table.
- Tuan's log puts the POD timeouts at 13:34, but the results file has them from 13:29 to 13:36.

Rows from earlier runs are unchanged. The README still says "Last updated September 17", so you may want to change that.

Theresa

Files are in output/:
- perf_results.db
- DockLine_4.2.0_Load_Results_2026-12-08.xlsx
