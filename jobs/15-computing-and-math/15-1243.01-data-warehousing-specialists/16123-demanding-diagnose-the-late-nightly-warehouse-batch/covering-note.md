Margaret,

I've prepared the three-page memo, the workbook and the scripts. Jerry and Ravi are each half right.

**1. Why it is late.** On the ten late mornings (February 4 to 14), P_BUYDESK finished at 04:09 on average. Without the causes below it would have finished at 03:20.

| Cause | Minutes |
|---|---|
| Truck-data jobs put first in the queue, January 19 | +26.8 |
| Database scratch space (tempdb) moved to slow disks, January 10 | +18.6 |
| Month boundaries ran out, so jobs reread January every night | +17.2 |
| Server patching delayed the order file (one night) | +4.5 |
| Data files moved to faster disks | −18.1 |
| **Total** | **+49.0** |

The proof is a replay of the scheduler. It reproduces all 3,872 logged job starts to the second.

**2. The eight requests.** Approve or change four, in this order:
- **CR-0421, changed (February 20):** put the Buy Desk's jobs first in the queue instead of holding the truck data.
- **CR-0418 (February 22):** add the missing month boundaries.
- **CR-0423 (March 4):** rewrite the price job.
- **CR-0415 (March 8):** move scratch space back to the local drives.

Decline CR-0412, CR-0416, CR-0419 and CR-0422. **On the $186,400 Arroyo quote: no.** It does not cover the slow volume.

**3. The 03:45 commitment.** February is lost either way.
- **If we do nothing:** we miss every morning through June 30.
- **With the plan:** we miss this week through Friday, then only April 15, May 13 and June 10. That meets 95% every month from March.
- **Those three mornings:** each follows monthly server patching. Moving the patching removes them, but that needs a new request from Jerry.

**Before you forward it**
- **February 22 is the only window that fits CR-0418.** If the board defers it on Thursday, the plan fails.
- **Jerry may contest the split between causes.** The 49.0 total holds, but the shares depend on how overlapping causes are counted. Adding them in calendar order gives scratch space 7.0 and the truck jobs 35.7. The memo says so.
- **January's figures may have changed.** The nightly jobs have been rewriting January's closed item and fill-rate figures since February 1. The logs can't show whether any changed, so Ravi should check with Finance.
- **Some inputs are assumptions.** The log ends with the February 13 night run, so this week's mornings are forecasts. CR-0423's saving relies on Ravi's November test and should be retimed on February data.
- **There is no "From" line.** Please add one.

Ravi can run everything with `run_all.py`; the README lists the numbers he should get.

Files are in output/:
- Buy_Desk_memo.docx
- Buy_Desk_figures.xlsx
- scripts/
