Ms. Hall,

I have prepared the workbook, the memorandum (three pages) and the change script with its back-out. The plan meets every requested time except Pricing's. It stays within the parallel-server limits on all 42 nights and needs no new equipment.

| Customer | Asked for | We commit to | Planned on the deciding night |
|---|---|---|---|
| Preload Plan, 214 centers | 04:00 local | 04:00 local | 03:40 Eastern (East and Central), 05:17 Eastern (West) |
| Linehaul balance | 05:00 | 05:00 | 04:58 |
| Shipper scorecards | 06:00 | 06:00 | 05:50 |
| Revenue flash, Dec. 1 and Jan. 1 | 06:00 | 06:00 | 05:52 |
| Price mart | 05:00 | **06:30** | 06:18 |
| Control Tower dashboard | Ten seconds at any hour | Ten seconds, **except two gaps a night of up to 10 minutes each** | About 02:50 and 04:05 |
| Departmental marts | 08:00 | 08:00 | 07:22 |

The planned times assume volume 4 percent over forecast and the longest start delay in the run log before every step. Linehaul is the tightest: 2 minutes to spare on December 14, or 14 on an average run.

**Before you forward the memorandum**
- **Two parts of the plan have not been proved in production.** These are loading the East ahead of the West, and the one-day refresh of three summaries. Both are tried on Sunday, November 22.
    - If the refresh fails, linehaul becomes 05:45 and the price mart 07:15.
    - If the split load fails, most of the early commitments fail on heavy nights. You would have to tell the customers that day.
- **Dropping the four scan indexes cannot be fully undone.** Rebuilding one over its full history would take about nine days. The script tests with them hidden first, then pauses before the drop.
- **The script has not been run against a database**, as I had none here. Mr. Adams should run its first two steps, which change nothing, before the window. It is due to him by noon on Wednesday, November 18.

**Answers needed by Wednesday, November 18**
1. Ms. Wells: does the western scan file hold every scan of the day? It arrives by 02:30, but Pacific midnight is 03:00 Eastern, and the contract requires every scan. I assumed it is complete. If it must wait until 03:00, scorecards miss 06:00 on 12 mornings and linehaul misses 05:00 on 16.
2. Ms. Patterson: can the December 9 failover exercise stay clear of 22:00 to 08:00? I assumed it can.
3. Mr. King and Mr. Adams: may jobs be held, rerun and repaired during the freeze, and can the link to Charlotte carry a faster load? I assumed yes to both. I found no capacity figure for the link.

I also found a need nobody listed: the rate quote system reads lane costs at 05:45 every morning, usually before they are ready. The plan has them ready by 05:30.

The memorandum is dated today, November 16, and signed by title only.

Files are in /work/output:
- edw_peak_plan.xlsx
- edw_peak_memo.docx
- edw_peak_change.sql
