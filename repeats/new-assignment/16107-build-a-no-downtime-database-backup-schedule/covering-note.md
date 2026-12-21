Ms. Fox, Ms. Morgan,

The weekly schedule workbook and the setup script are ready. **I had no SQL Server here, so the script has never been run.** I checked the timing and failover logic in a separate simulation that read its windows and database list from the script. February 19 will be the script's first real run.

**The schedule**

The new backups never put HangarLog in read-only mode. The old job will do so for the last time in the early hours of Sunday, February 22.

| | SQL02 | SQL03 |
|---|---|---|
| Full backups | Tier 1 daily, Tier 3 weekly | Tier 2 daily, HL_Training weekly |
| First backup starts | 05:15 | 08:15 (Sat 07:30) |
| Latest finish, today's sizes | 06:58 | 10:21 |
| Latest finish, with six months of growth | 07:27 | 10:36 |
| Highest read sessions / limit | 860 / 900 | 590 / 640 |
| Commit latency / limit | 7.9 / 10 ms | 2.9 / 10 ms |
| Redo delay / limit | 6 / 60 s | 38 / 60 s |

- **Why mornings:** read sessions reach 1,179 at night, more than either secondary may carry alone.
- **Log backups:** they run day and night at the DBS-07 intervals, normally on SQL02.
- **Failover:** SQL01 and SQL02 swap places with no edits. If a secondary fails, the rule 3.4 arrangements start by themselves.

**For Ms. Fox**
- **Sessions:** on weekdays around 10:00, SQL02 may reach 96% of its session limit. About 4% more sessions would reach it. The files give no session growth, so I assumed none.
- **Database growth:** please have the schedule reviewed in September, and again when HL_Docs_2027 opens. By about then, SQL03 could no longer cover everything if SQL02 failed.

**For Ms. Morgan**
1. **Order:** run the script on both secondaries first, then on the primary. It stops with a message if the order is wrong or an old backup job is still running.
2. **February 22:** start after the old Sunday job ends, at about 05:50, and finish the primary by 06:15. Any time up to 09:00 still works.
3. **Test cluster:** the script writes to `\\GSO-BK01\sqlbackup\HLAG01`. Before February 19, please make sure the test cluster cannot reach the production share. It also needs an availability group named HLAG01, the same linked servers and the DBA On Call operator.
4. **First check on February 19:** on a secondary, run `SELECT * FROM DBAUtil.bkp.RoutingNow`. It must show the routing lists, because a node starts full backups only once it sees it is off the list.
5. **Old jobs:** the script deletes the three jobs and the two procedures they called. `current_backup_jobs.sql` restores them, and the steps back are at the end of the script.

**My decisions, for you to confirm**
- If application sessions are still on a node 10 minutes after its planned start, the backup goes ahead and logs a warning. DBS-07 does not cover this case.
- I added a daily 13:30 check that e-mails DBA On Call if a backup is missing or a new database has no schedule.
- If SQL01 is down on a Saturday while SQL02 is primary, part of Tier 2 waits until Sunday because of CHECKDB.

Files are in output/:
- HLAG01_weekly_backup_schedule.xlsx
- HLAG01_backup_and_routing.sql
