Anita,

I found five errors in `post_hour_bank`, all in how it was carried over to Postgres. The repost script, the monthly check script and Peggy's workbook are ready. I tested everything on copies of the July 8 dump; nothing has run on production.

**What was wrong**

| Error | Rule | Effect |
|---|---|---|
| Anything accepted or entered on the 20th was left for the next run | 2 | Five employer reports and one adjustment missed their month |
| New members were skipped | 4 | 15 members had hours posted but no bank |
| Hours or adjustments were multiplied when a member had more than one report or adjustment | 5 | 16 lines overstated |
| The bank maximum was applied before the charge | 8 | 125 members with full or nearly full banks lost up to a month's hours |
| Rates came from the work month, not the coverage month | 9 | 121 Residential members were charged 110 for July, not 115. No ticket mentions this. |

**What changes**
- 393 lines change, for 239 members. Coverage changes for 15 of them.
- **Gain June (9):** Aguilar, Luis Arneson, Erwin, Fischer, Rick Hadley, Kovac, Marlow, Radke and Shively.
- **Gain July (5):** Davenport, Maddox, Odom, Pickett and Wadsworth.
- **Lose July (3), for Peggy to decide:** Luis Arneson, Kovac and McKinnon. Arneson and Kovac are also in the June gains.
- The system was right on two tickets: 1192 (Garrity) and 1211 (Leavitt).

**How I tested it**
- The corrected function reproduced all 15 months of audited Access postings, January 2025 through March 2026, with no differences.
- A separate calculation from the raw records matched every reposted June and July line.
- When I forced a failure partway through the repost, nothing changed.
- The check script passes every Access month and both corrected runs. It fails both bad runs.

**Before Monday evening**
- The script stops, changes nothing and names the members if any result differs from Peggy's workbook. That could happen if someone changes a member's plan or closed month after July 8. The top of the script explains how to accept a difference.
- The reversals and new runs are recorded under `tflores`. I assumed that login, so change it at the top if it is wrong.
- Saving reports or adjustments pauses for a few seconds while it runs.
- Peggy's staff should hold the ticket answers until the repost is confirmed. Kovac's answer (1204) also waits for her decision.

After the repost, run the check script for both April and May. On July 21, run it right after the June posting.

My test database and working files, which contain member data, are still in `/tmp/pg` and `/work/tmp` on this machine. I was not permitted to delete them, so please have them removed.

Files are in /work/output:
- 01_fix_and_repost_2026-07-13.sql
- 02_check_posting_run.sql
- Hour_Bank_Corrections_June_July_2026.xlsx
