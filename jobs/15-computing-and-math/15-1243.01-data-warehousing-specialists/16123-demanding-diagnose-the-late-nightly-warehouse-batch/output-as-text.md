# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Buy\_Desk\_figures.xlsx

[Open the file](output/Buy_Desk_figures.xlsx) · Excel workbook, 106 KB

**Sheet: Read me**

| P\_BUYDESK late finishes: night-by-night figures |   |
|---|---|
| Purpose | Supports the memo of February 18, 2026 to Margaret Fields. Built by the scripts in the scripts folder from the files supplied; nothing was typed in by hand except decisions, dates and reasons. |
| Sheet | What it holds |
| Memo figures | Each number in the memo, linked to its source sheet |
| Change requests | Decision, date, claim and estimated worth of the eight requests |
| Finish by night | 90 logged nights: order file, finish, late or not, replay and model check |
| Causes by night | 30 nights since the storage move, delay split by cause |
| Buy Desk path | Order path job by job from the log, no model |
| Storage proof | Waits per GB before and after, and weekly file statistics |
| Boundary proof | Rows read by the open-month jobs each night, and the partition count |
| Slot trial | December trial of six slots |
| Requests by night | Each request replayed on the ten late nights |
| Forecast by month | The 95% commitment each month, three cases |
| Forecast by night | 116 nights, February 15 to June 29, three cases |
| Plan tests | The plan with one piece removed or added, and volumes 4% higher |
| Windows | Rebuild time against each maintenance window |
| Job model | Job lengths, priorities and weekday split behind the forecast |
| Measured and estimated | Finish times, waits, rows, the six-slot trial and the replay check are measured. Causes are worked out from measured job times. Forecasts, request savings and window lengths are estimates. |
| Dates | Batch date = the evening the run starts. The commitment is counted by the morning it is read, one day later. The log ends with the night of February 13, so the mornings of February 16 to 18 are forecasts here. |
| Assumption: volumes | Planning's weekly order lines of February 12, split Sunday to Friday as in the six weeks from January 4. Scans and line events follow at 12 and 20 per order line, exact in the log. |
| Assumption: rewrites | QA prototype ratios (35% and 50% of run time) hold on current data. Not checked here; CR-0423 should be re-timed on February data before release. |
| Assumption: tempdb | Back on the local drives, tempdb waits return to the seconds per GB logged before January 10. |
| Assumption: patch nights | The order file keeps arriving at about 00:32 on the second Tuesday of each month, as on all four so far. |
| Assumption: releases | A Wednesday release or Friday setting is in force for that night's batch; a Sunday window change for Sunday night's. |

**Sheet: Memo figures**

| Every figure in the memo and where it comes from |   |   |
|---|---|---|
| Each value is a live link to the sheet named. Minutes: plus = later, minus = earlier. |   |   |
| Figure | Value | Sheet |
| Average finish on the ten late mornings | 04:09 | Causes by night |
| Average finish on the same mornings with none of the causes | 03:20 | Causes by night |
| Delay explained, minutes | 48.9967 | Causes by night |
| Share: tempdb moved to the slow disk tier | 18.6038 | Causes by night |
| Share: Data files moved to faster disks | -18.0788 | Causes by night |
| Share: Fleet jobs at priority 10 | 26.8129 | Causes by night |
| Share: Month boundaries ran out at January 1 | 17.1774 | Causes by night |
| Share: Order file late after server patching | 4.4737 | Causes by night |
| Share: storage move as a whole (tempdb plus data files) | 0.525 | Causes by night |
| Undone alone, minutes recovered: tempdb moved to the slow disk tier | 24.9177 | Causes by night |
| Undone alone, minutes recovered: Data files moved to faster disks | -17.9907 | Causes by night |
| Undone alone, minutes recovered: Fleet jobs at priority 10 | 12.9917 | Causes by night |
| Undone alone, minutes recovered: Month boundaries ran out at January 1 | 21.1442 | Causes by night |
| Undone alone, minutes recovered: Order file late after server patching | 4.875 | Causes by night |
| Calendar order: tempdb | 7.0171 | Causes by night |
| Calendar order: fleet jobs | 35.7159 | Causes by night |
| Late order file, morning of February 11 alone | 44.7368 | Causes by night |
| February: mornings / late doing nothing | 24 / 22 | Forecast by month |
| February: late with the plan | 15 | Forecast by month |
| February: late with the plan and patching moved | 15 | Forecast by month |
| March: mornings / late doing nothing | 26 / 26 | Forecast by month |
| March: late with the plan | 0 | Forecast by month |
| March: late with the plan and patching moved | 0 | Forecast by month |
| April: mornings / late doing nothing | 26 / 26 | Forecast by month |
| April: late with the plan | 1 | Forecast by month |
| April: late with the plan and patching moved | 0 | Forecast by month |
| May: mornings / late doing nothing | 26 / 26 | Forecast by month |
| May: late with the plan | 1 | Forecast by month |
| May: late with the plan and patching moved | 0 | Forecast by month |
| June: mornings / late doing nothing | 26 / 26 | Forecast by month |
| June: late with the plan | 1 | Forecast by month |
| June: late with the plan and patching moved | 0 | Forecast by month |
| November 2025 late / mornings | 4 / 24 | Forecast by month |
| December 2025 late / mornings | 7 / 27 | Forecast by month |
| Average finish, February (from 16th), doing nothing | 04:13 | Forecast by month |
| Average finish, February (from 16th), plan | 03:27 | Forecast by month |
| Average finish, March, doing nothing | 04:51 | Forecast by month |
| Average finish, March, plan | 02:26 | Forecast by month |
| Average finish, April, doing nothing | 05:27 | Forecast by month |
| Average finish, April, plan | 02:23 | Forecast by month |
| Average finish, May, doing nothing | 06:14 | Forecast by month |
| Average finish, May, plan | 02:33 | Forecast by month |
| Average finish in June, doing nothing | 07:11 | Forecast by night |
| Average finish in June, plan | 02:46 | Forecast by night |
| Plan: finish on the morning of February 21 | 2026-02-21 03:41 | Forecast by night |
| Plan: chance late, February 21 | 0.446 | Forecast by night |
| Plan: finish on the morning of March 11 | 2026-03-11 03:39 | Forecast by night |
| Plan: chance late, March 11 | 0.352 | Forecast by night |
| Plan: latest P\_DISPATCH to June 30 | 01:19 | Forecast by night |
| Undoing January only: late mornings in June | 7 | Plan tests |
| June order lines per night against February 1 to 13 | 0.2272 | Forecast by night |
| CR-0412: late mornings left, of ten | 5 | Requests by night |
| CR-0421 as written: P\_DISPATCH missed, of ten | 10 | Requests by night |
| June without CR-0423: expected misses, chance included | 3.405 | Plan tests |
| June without CR-0423: chance of meeting 95% | 0.062 | Plan tests |
| June with the plan: chance of meeting 95% | 0.975 | Plan tests |
| CR-0421: minutes on the ten late nights | -42.4267 | Change requests |

… (38 more rows in the original file)

**Sheet: Change requests**

| The eight requests: decision, date and worth to P\_BUYDESK |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 'Ten late nights' = average change had only this been in place (sheet 'Requests by night'). 'June, with the plan' = what it adds to or takes from the plan's average June finish (sheet 'Plan tests'). |   |   |   |   |   |   |   |
| Minus = earlier. All are estimates except the CR-0416 six-slot figure in 'Slot trial', which is measured. |   |   |   |   |   |   |   |
| Request | Change | Decision | Date | Requester's claim | Ten late nights, min | June, with the plan, min | Reason |
| CR-0421 | Hold the fleet jobs until P\_BUYDESK has finished | Change | Friday February 20 | Buy Desk goes first | -42.4267 | -48.4998 | As written P\_DISPATCH would have missed 05:00 on all ten mornings. Instead set the 25 jobs P\_BUYDESK depends on (P\_BUYDESK included; sheet 'Job model') to priority 5. Fleet stays at 10, all else at 50. |
| CR-0418 | Month boundaries to December 2027 | Approve | Sunday February 22 | None for the batch | -21.1442 | -171.386 | The cause that grows every night. Only the February 22 window is long enough; by March 8 the rebuild needs 5 h 04 min against 4 h 30 min (clocks change at 02:00). |
| CR-0423 | A\_PRICE\_WATERFALL, changed lines only | Approve | Wednesday March 4; March 11 in reserve | Halves one job. Nice to have | -1.2417 | -31.1156 | Worth little until the other three are in, then it is the job P\_BUYDESK waits for. 34 of the 40 developer hours before the freeze. Condition: repeat the QA timing on February data first. |
| CR-0415 | tempdb back to the local NVMe drives | Approve | Sunday March 8 | Not measured | -24.9177 | -42.4935 | 45 minutes in the window that the rebuild cannot use. Needs a written exception to the no-local-disk standard: tempdb is rebuilt empty at each restart, so it holds nothing to replicate. |
| CR-0412 | All-flash tier, \$186,400 | Decline | Let the quote lapse on February 27 | 35 to 45 min off the batch | -17.8303 | -12.952 | Does not include DWTMP01, the one slow volume. Cannot be in before April 12 (five weeks, then the freeze). Figures assume the full 60% the quote will not guarantee. |
| CR-0416 | Worker slots 4 to 8 | Decline |   | Up to half of an hour's queueing | 147.682 | 178.427 | The December trial of six slots slowed every job by more than a third and P\_BUYDESK finished 84 minutes later than expected. The server has 12 cores. |
| CR-0419 | A\_INV\_SNAPSHOT, changes only | Decline |   | About 80 min out of the batch | -2.0276 | 0 | P\_BUYDESK does not wait for this job. 56 hours does not fit the 40 available before the freeze. P\_INVENTORY already meets 05:30 every morning to June 30. |
| CR-0422 | Start the batch at 21:45 | Decline |   | 45 minutes | 0 | 0 | Every source closes its day at 22:30 and the order file lands around 22:40. There is nothing to load at 21:45. |
| Added | Move the monthly restart of OMSAPP01/02 and ERPWEB01 clear of the batch | Raise as new | In place for April 14 |   | -4.875 |   | Four patch Tuesdays out of four brought the order file about 1 h 50 min late. Not one of the eight requests; it needs its own. |

**Sheet: Finish by night**

| P\_BUYDESK finish time, every logged night |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| From job\_run\_history.csv, converted from UTC to local time. A morning is late when P\_BUYDESK ends after 03:45:00. |   |   |   |   |   |   |   |   |   |   |   |
| Replay = finish time worked out again from job lengths and release times only. It matches the log to the second on every night. |   |   |   |   |   |   |   |   |   |   |   |
| Model = finish time from the fitted job lengths used for the forecast. The three six-slot trial nights are not modelled. |   |   |   |   |   |   |   |   |   |   |   |
| Batch date (night) | Morning read | Month of morning | Order lines | Order file arrived | P\_BUYDESK finished | Minutes after 03:45 | Late? | Replay finish | Job starts that differ | Model finish | Model error, min |
| 2025-11-02 | 2025-11-03 | 2025-11 | 121500 | 2025-11-02 22:35 | 2025-11-03 03:04 | -40.2 | 0 | 2025-11-03 03:04 | 0 | 2025-11-03 03:09 | 4.65 |
| 2025-11-03 | 2025-11-04 | 2025-11 | 111288 | 2025-11-03 22:42 | 2025-11-04 02:52 | -52.0833 | 0 | 2025-11-04 02:52 | 0 | 2025-11-04 02:50 | -2.9167 |
| 2025-11-04 | 2025-11-05 | 2025-11 | 121452 | 2025-11-04 22:44 | 2025-11-05 03:06 | -38.2333 | 0 | 2025-11-05 03:06 | 0 | 2025-11-05 03:05 | -0.8 |
| 2025-11-05 | 2025-11-06 | 2025-11 | 122261 | 2025-11-05 22:35 | 2025-11-06 03:29 | -15.4 | 0 | 2025-11-06 03:29 | 0 | 2025-11-06 03:10 | -19.0667 |
| 2025-11-06 | 2025-11-07 | 2025-11 | 132684 | 2025-11-06 22:41 | 2025-11-07 03:33 | -11.5833 | 0 | 2025-11-07 03:33 | 0 | 2025-11-07 03:23 | -10.1167 |
| 2025-11-07 | 2025-11-08 | 2025-11 | 140055 | 2025-11-07 22:36 | 2025-11-08 03:28 | -16.0667 | 0 | 2025-11-08 03:28 | 0 | 2025-11-08 03:36 | 7.7333 |
| 2025-11-09 | 2025-11-10 | 2025-11 | 105383 | 2025-11-09 22:36 | 2025-11-10 02:58 | -46.45 | 0 | 2025-11-10 02:58 | 0 | 2025-11-10 03:02 | 3.9667 |
| 2025-11-10 | 2025-11-11 | 2025-11 | 121228 | 2025-11-10 22:46 | 2025-11-11 03:12 | -32.1 | 0 | 2025-11-11 03:12 | 0 | 2025-11-11 03:08 | -4.2 |
| 2025-11-11 | 2025-11-12 | 2025-11 | 116075 | 2025-11-12 00:32 | 2025-11-12 03:40 | -4.2167 | 0 | 2025-11-12 03:40 | 0 | 2025-11-12 03:41 | 0.9667 |
| 2025-11-12 | 2025-11-13 | 2025-11 | 139248 | 2025-11-12 22:39 | 2025-11-13 03:35 | -10 | 0 | 2025-11-13 03:35 | 0 | 2025-11-13 03:33 | -1.4667 |
| 2025-11-13 | 2025-11-14 | 2025-11 | 135885 | 2025-11-13 22:46 | 2025-11-14 03:52 | 7.75 | 1 | 2025-11-14 03:52 | 0 | 2025-11-14 03:30 | -22.3167 |
| 2025-11-14 | 2025-11-15 | 2025-11 | 139378 | 2025-11-14 22:37 | 2025-11-15 03:29 | -15.8833 | 0 | 2025-11-15 03:29 | 0 | 2025-11-15 03:35 | 6.5333 |
| 2025-11-16 | 2025-11-17 | 2025-11 | 112284 | 2025-11-16 22:45 | 2025-11-17 02:54 | -50.0833 | 0 | 2025-11-17 02:54 | 0 | 2025-11-17 03:16 | 21.5667 |
| 2025-11-17 | 2025-11-18 | 2025-11 | 119362 | 2025-11-17 22:43 | 2025-11-18 03:03 | -41.6667 | 0 | 2025-11-18 03:03 | 0 | 2025-11-18 03:27 | 24.1 |
| 2025-11-18 | 2025-11-19 | 2025-11 | 115279 | 2025-11-18 22:42 | 2025-11-19 02:59 | -45.0833 | 0 | 2025-11-19 02:59 | 0 | 2025-11-19 03:21 | 21.1667 |
| 2025-11-19 | 2025-11-20 | 2025-11 | 123034 | 2025-11-19 22:38 | 2025-11-20 03:08 | -36.8833 | 0 | 2025-11-20 03:08 | 0 | 2025-11-20 03:11 | 3.5 |
| 2025-11-20 | 2025-11-21 | 2025-11 | 150804 | 2025-11-20 22:42 | 2025-11-21 03:55 | 10.6833 | 1 | 2025-11-21 03:55 | 0 | 2025-11-21 03:49 | -6.4 |
| 2025-11-21 | 2025-11-22 | 2025-11 | 153936 | 2025-11-21 22:41 | 2025-11-22 03:54 | 9.55 | 1 | 2025-11-22 03:54 | 0 | 2025-11-22 03:53 | -1.0333 |
| 2025-11-23 | 2025-11-24 | 2025-11 | 128921 | 2025-11-23 22:36 | 2025-11-24 03:22 | -22.0167 | 0 | 2025-11-24 03:22 | 0 | 2025-11-24 03:19 | -3.05 |
| 2025-11-24 | 2025-11-25 | 2025-11 | 133502 | 2025-11-24 22:39 | 2025-11-25 03:23 | -21.9167 | 0 | 2025-11-25 03:23 | 0 | 2025-11-25 03:27 | 4.5 |
| 2025-11-25 | 2025-11-26 | 2025-11 | 131782 | 2025-11-25 22:40 | 2025-11-26 03:16 | -28.7667 | 0 | 2025-11-26 03:16 | 0 | 2025-11-26 03:25 | 8.9 |
| 2025-11-26 | 2025-11-27 | 2025-11 | 144638 | 2025-11-26 22:42 | 2025-11-27 03:45 | 0.8 | 1 | 2025-11-27 03:45 | 0 | 2025-11-27 03:40 | -4.9 |
| 2025-11-27 | 2025-11-28 | 2025-11 | 75566 | 2025-11-27 22:36 | 2025-11-28 02:08 | -96.1167 | 0 | 2025-11-28 02:08 | 0 | 2025-11-28 02:08 | -0.4 |
| 2025-11-28 | 2025-11-29 | 2025-11 | 119217 | 2025-11-28 22:37 | 2025-11-29 03:10 | -34.9667 | 0 | 2025-11-29 03:10 | 0 | 2025-11-29 03:06 | -3.8333 |
| 2025-11-30 | 2025-12-01 | 2025-12 | 96900 | 2025-11-30 22:36 | 2025-12-01 02:41 | -63.9167 | 0 | 2025-12-01 02:41 | 0 | 2025-12-01 02:36 | -5.05 |
| 2025-12-01 | 2025-12-02 | 2025-12 | 124532 | 2025-12-01 22:41 | 2025-12-02 03:13 | -31.05 | 0 | 2025-12-02 03:13 | 0 | 2025-12-02 03:10 | -3.2 |
| 2025-12-02 | 2025-12-03 | 2025-12 | 127807 | 2025-12-02 22:42 | 2025-12-03 03:14 | -30.1667 | 0 | 2025-12-03 03:14 | 0 | 2025-12-03 03:15 | 0.9833 |
| 2025-12-03 | 2025-12-04 | 2025-12 | 123563 | 2025-12-03 22:37 | 2025-12-04 03:33 | -11.4833 | 0 | 2025-12-04 03:33 | 0 | 2025-12-04 03:12 | -21.15 |
| 2025-12-04 | 2025-12-05 | 2025-12 | 133671 | 2025-12-04 22:39 | 2025-12-05 03:20 | -24.9167 | 0 | 2025-12-05 03:20 | 0 | 2025-12-05 03:24 | 4.7333 |
| 2025-12-05 | 2025-12-06 | 2025-12 | 146071 | 2025-12-05 22:43 | 2025-12-06 03:39 | -5.5667 | 0 | 2025-12-06 03:39 | 0 | 2025-12-06 03:42 | 3.4167 |
| 2025-12-07 | 2025-12-08 | 2025-12 | 109882 | 2025-12-07 22:41 | 2025-12-08 03:15 | -29.9 | 0 | 2025-12-08 03:15 | 0 | 2025-12-08 02:51 | -23.2167 |
| 2025-12-08 | 2025-12-09 | 2025-12 | 130650 | 2025-12-08 22:42 | 2025-12-09 03:23 | -21.8667 | 0 | 2025-12-09 03:23 | 0 | 2025-12-09 03:20 | -2.8333 |
| 2025-12-09 | 2025-12-10 | 2025-12 | 133269 | 2025-12-10 00:29 | 2025-12-10 03:53 | 8.3 | 1 | 2025-12-10 03:53 | 0 | 2025-12-10 03:55 | 1.7167 |
| 2025-12-10 | 2025-12-11 | 2025-12 | 137456 | 2025-12-10 22:39 | 2025-12-11 03:31 | -13.7833 | 0 | 2025-12-11 03:31 | 0 | 2025-12-11 03:31 | -0.1833 |
| 2025-12-11 | 2025-12-12 | 2025-12 | 146072 | 2025-12-11 22:35 | 2025-12-12 04:15 | 30.8 | 1 | 2025-12-12 04:15 | 0 | 2025-12-12 03:45 | -30.1667 |
| 2025-12-12 | 2025-12-13 | 2025-12 | 155984 | 2025-12-12 22:37 | 2025-12-13 04:01 | 16.2667 | 1 | 2025-12-13 04:01 | 0 | 2025-12-13 04:21 | 20.5667 |
| 2025-12-14 | 2025-12-15 | 2025-12 | 110349 | 2025-12-14 22:40 | 2025-12-15 02:53 | -51.3 | 0 | 2025-12-15 02:53 | 0 | 2025-12-15 03:13 | 19.8333 |
| 2025-12-15 | 2025-12-16 | 2025-12 | 136716 | 2025-12-15 22:41 | 2025-12-16 05:02 | 77.2667 | 1 | 2025-12-16 05:02 | 0 | trial |   |
| 2025-12-16 | 2025-12-17 | 2025-12 | 124934 | 2025-12-16 22:35 | 2025-12-17 04:42 | 57.9333 | 1 | 2025-12-17 04:42 | 0 | trial |   |
| 2025-12-17 | 2025-12-18 | 2025-12 | 126851 | 2025-12-17 22:46 | 2025-12-18 04:30 | 45.5333 | 1 | 2025-12-18 04:30 | 0 | trial |   |
| 2025-12-18 | 2025-12-19 | 2025-12 | 147014 | 2025-12-18 22:41 | 2025-12-19 03:40 | -4.9833 | 0 | 2025-12-19 03:40 | 0 | 2025-12-19 03:44 | 4.1167 |
| 2025-12-19 | 2025-12-20 | 2025-12 | 156147 | 2025-12-19 22:41 | 2025-12-20 03:52 | 7.6333 | 1 | 2025-12-20 03:52 | 0 | 2025-12-20 03:56 | 3.8667 |
| 2025-12-21 | 2025-12-22 | 2025-12 | 120565 | 2025-12-21 22:46 | 2025-12-22 03:32 | -12.8833 | 0 | 2025-12-22 03:32 | 0 | 2025-12-22 03:29 | -2.8167 |
| 2025-12-22 | 2025-12-23 | 2025-12 | 127025 | 2025-12-22 22:43 | 2025-12-23 03:39 | -5.6667 | 0 | 2025-12-23 03:39 | 0 | 2025-12-23 03:18 | -20.75 |
| 2025-12-23 | 2025-12-24 | 2025-12 | 129394 | 2025-12-23 22:37 | 2025-12-24 03:42 | -2.7667 | 0 | 2025-12-24 03:42 | 0 | 2025-12-24 03:20 | -21.6167 |
| 2025-12-24 | 2025-12-25 | 2025-12 | 77196 | 2025-12-24 22:38 | 2025-12-25 02:06 | -98.5667 | 0 | 2025-12-25 02:06 | 0 | 2025-12-25 02:08 | 1.7333 |
| 2025-12-25 | 2025-12-26 | 2025-12 | 87701 | 2025-12-25 22:46 | 2025-12-26 02:26 | -78.25 | 0 | 2025-12-26 02:26 | 0 | 2025-12-26 02:32 | 5.9833 |
| 2025-12-26 | 2025-12-27 | 2025-12 | 123090 | 2025-12-26 22:41 | 2025-12-27 03:18 | -27 | 0 | 2025-12-27 03:18 | 0 | 2025-12-27 03:17 | -1 |
| 2025-12-28 | 2025-12-29 | 2025-12 | 97044 | 2025-12-28 22:41 | 2025-12-29 02:52 | -53 | 0 | 2025-12-29 02:52 | 0 | 2025-12-29 02:45 | -6.85 |
| 2025-12-29 | 2025-12-30 | 2025-12 | 107929 | 2025-12-29 22:40 | 2025-12-30 02:55 | -49.35 | 0 | 2025-12-30 02:55 | 0 | 2025-12-30 02:54 | -0.7833 |
| 2025-12-30 | 2025-12-31 | 2025-12 | 101013 | 2025-12-30 22:36 | 2025-12-31 02:39 | -65.7667 | 0 | 2025-12-31 02:39 | 0 | 2025-12-31 02:42 | 3.0667 |
| 2025-12-31 | 2026-01-01 | 2026-01 | 102593 | 2025-12-31 22:36 | 2026-01-01 02:52 | -52.5833 | 0 | 2026-01-01 02:52 | 0 | 2026-01-01 02:44 | -7.7333 |
| 2026-01-01 | 2026-01-02 | 2026-01 | 116940 | 2026-01-01 22:46 | 2026-01-02 02:58 | -46.1667 | 0 | 2026-01-02 02:58 | 0 | 2026-01-02 02:58 | 0.1 |
| 2026-01-02 | 2026-01-03 | 2026-01 | 122398 | 2026-01-02 22:40 | 2026-01-03 03:02 | -42.9 | 0 | 2026-01-03 03:02 | 0 | 2026-01-03 03:07 | 5.3333 |
| 2026-01-04 | 2026-01-05 | 2026-01 | 108045 | 2026-01-04 22:35 | 2026-01-05 03:03 | -41.8833 | 0 | 2026-01-05 03:03 | 0 | 2026-01-05 03:04 | 1.6167 |

… (35 more rows in the original file)

**Sheet: Causes by night**

| Minutes of the P\_BUYDESK finish time that belong to each cause |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each night was replayed with every combination of the six causes left in or taken out (64 replays a night), using that night's own job times. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A cause's share is its average effect across all the combinations (the Shapley value), so the shares add up to the whole delay and do not depend on the order of counting. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 'If undone alone' is the other useful question: how much earlier the night would have finished had only that cause been absent. Causes overlap, so this column does not add up. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 'Calendar order' adds the causes in the order they happened. The total is the same; the split moves because jobs overlap. Minus = earlier. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Average | Finished | Finish with none of the causes | Delay, min | tempdb moved to the slow disk tier | Data files moved to faster disks | Fleet jobs at priority 10 | Month boundaries ran out at January 1 | Order file late after server patching | Failed jobs and retries | Check: shares less delay | If undone alone: tempdb moved to the slow disk tier | If undone alone: Data files moved to faster disks | If undone alone: Fleet jobs at priority 10 | If undone alone: Month boundaries ran out at January 1 | If undone alone: Order file late after server patching |
| January 11 to 18: new storage only | 03:06 | 03:21 | -14.8333 | -1.4608 | -22.2371 | 0 | 0 | 8.8634 | 0 | 0 | 5.8045 | -15.9956 | 0 | 0 | 10.7619 |
| January 19 to 30: fleet jobs added | 03:45 | 03:24 | 21.2061 | 11.9721 | -18.8188 | 28.0751 | 0 | 0 | -0.0214 | 0 | 15.2488 | -16.9294 | 28.3136 | 0 | 0 |
| February 1 to 13: boundaries run out | 04:02 | 03:16 | 46.6 | 18.2294 | -17.5824 | 27.0352 | 15.1834 | 3.7281 | 0.0054 | 0 | 23.3484 | -17.4129 | 10.6056 | 15.5452 | 4.0625 |
| The ten late nights, February 3 to 13 | 04:09 | 03:20 | 48.9967 | 18.6038 | -18.0788 | 26.8129 | 17.1774 | 4.4737 | 0.0065 | 0 | 24.9177 | -17.9907 | 12.9917 | 21.1442 | 4.875 |
| Batch date (night) | Finished | Finish with none of the causes | Delay, min | tempdb moved to the slow disk tier | Data files moved to faster disks | Fleet jobs at priority 10 | Month boundaries ran out at January 1 | Order file late after server patching | Failed jobs and retries | Check: shares less delay | If undone alone: tempdb moved to the slow disk tier | If undone alone: Data files moved to faster disks | If undone alone: Fleet jobs at priority 10 | If undone alone: Month boundaries ran out at January 1 | If undone alone: Order file late after server patching |
| 2026-01-11 | 2026-01-12 02:34 | 2026-01-12 03:01 | -27.0833 | -2.5639 | -24.5146 | 0 | 0 | 0 | 0 | 0 | 7.1273 | -14.8234 | 0 | 0 | 0 |
| 2026-01-12 | 2026-01-13 02:54 | 2026-01-13 03:23 | -28.3833 | -1.7534 | -26.6311 | 0 | 0 | 0 | 0 | 0 | 7.6559 | -17.2218 | 0 | 0 | 0 |
| 2026-01-13 | 2026-01-14 03:59 | 2026-01-14 02:51 | 68.45 | 18.1654 | -11.7667 | 0 | 0 | 62.0438 | 0 | 0 | 28.3935 | -8.7053 | 0 | 0 | 75.3333 |
| 2026-01-14 | 2026-01-15 03:03 | 2026-01-15 03:34 | -30.5333 | -0.9998 | -29.541 | 0 | 0 | 0 | 0 | 0 | 9.2431 | -19.2981 | 0 | 0 | 0 |
| 2026-01-15 | 2026-01-16 03:00 | 2026-01-16 03:29 | -29.3667 | -1.941 | -27.4302 | 0 | 0 | 0 | 0 | 0 | 7.9454 | -17.5438 | 0 | 0 | 0 |
| 2026-01-16 | 2026-01-17 03:22 | 2026-01-17 03:52 | -29.4167 | -10.4784 | -18.9374 | 0 | 0 | 0 | 0 | 0 | -9.7622 | -18.2212 | 0 | 0 | 0 |
| 2026-01-18 | 2026-01-19 02:50 | 2026-01-19 03:18 | -27.5 | -10.6546 | -16.8387 | 0 | 0 | 0 | 0 | 0 | -9.9717 | -16.1558 | 0 | 0 | 0 |
| 2026-01-19 | 2026-01-20 04:04 | 2026-01-20 03:21 | 43.0333 | 16.2518 | -17.3088 | 44.0966 | 0 | 0 | 0 | 0 | 16.2193 | -18.9206 | 40.2167 | 0 | 0 |
| 2026-01-20 | 2026-01-21 03:14 | 2026-01-21 03:15 | -0.45 | -4.5763 | -17.7377 | 24.6979 | 0 | 0 | -2.8382 | 0 | 8.3665 | -18.3983 | 26.8333 | 0 | 0 |
| 2026-01-21 | 2026-01-22 03:52 | 2026-01-22 03:31 | 20.7333 | 5.9442 | -24.2105 | 39.0029 | 0 | 0 | 0 | 0 | 14.6468 | -18.0768 | 44.95 | 0 | 0 |
| 2026-01-22 | 2026-01-23 03:55 | 2026-01-23 03:29 | 26.8333 | 17.7974 | -16.9047 | 25.9339 | 0 | 0 | 0 | 0 | 21.4031 | -15.0854 | 27.2167 | 0 | 0 |
| 2026-01-23 | 2026-01-24 03:56 | 2026-01-24 04:00 | -4.6667 | 2.8931 | -25.6523 | 18.0987 | 0 | 0 | 0 | 0 | 10.5613 | -17.6261 | 25.2167 | 0 | 0 |
| 2026-01-25 | 2026-01-26 03:34 | 2026-01-26 03:11 | 22.8167 | 9.3637 | -17.058 | 30.5071 | 0 | 0 | 0 | 0 | 10.062 | -17.5034 | 31.1333 | 0 | 0 |
| 2026-01-26 | 2026-01-27 03:20 | 2026-01-27 03:02 | 18.1333 | 11.9632 | -16.4934 | 22.671 | 0 | 0 | 0 | 0 | 10.5683 | -15.4674 | 18.9 | 0 | 0 |
| 2026-01-27 | 2026-01-28 03:35 | 2026-01-28 03:13 | 22.05 | 9.7668 | -18.3116 | 27.9876 | 0 | 0 | 2.6029 | 0 | 9.9849 | -19.7357 | 22.5667 | 0 | 0 |
| 2026-01-28 | 2026-01-29 03:37 | 2026-01-29 03:12 | 24.4 | 19.6491 | -17.8657 | 22.62 | 0 | 0 | 0 | 0 | 18.8252 | -13.924 | 20.2667 | 0 | 0 |
| 2026-01-29 | 2026-01-30 04:07 | 2026-01-30 03:33 | 33.5167 | 23.5371 | -17.3658 | 27.3425 | 0 | 0 | 0 | 0 | 24.5991 | -14.9344 | 26.9167 | 0 | 0 |
| 2026-01-30 | 2026-01-31 04:06 | 2026-01-31 03:40 | 26.8667 | 19.1032 | -18.0983 | 25.8677 | 0 | 0 | 0 | 0 | 22.5008 | -16.5508 | 27.2333 | 0 | 0 |
| 2026-02-01 | 2026-02-02 03:25 | 2026-02-02 02:55 | 30.25 | 14.9703 | -15.6327 | 29.6286 | 1.2812 | 0 | 0 | 0 | 13.6256 | -14.3348 | 1.75 | -14.2833 | 0 |
| 2026-02-02 | 2026-02-03 03:29 | 2026-02-03 02:50 | 38.9833 | 17.7438 | -14.5676 | 26.6655 | 9.1461 | 0 | 0 | 0 | 17.3776 | -14.7124 | -4.4 | -10.6167 | 0 |
| 2026-02-03 | 2026-02-04 03:54 | 2026-02-04 03:18 | 35.8833 | 17.522 | -16.5568 | 24.6787 | 10.1751 | 0 | 0.0651 | 0 | 28.6458 | -16.5 | 24.5833 | 17.3667 | 0 |
| 2026-02-04 | 2026-02-05 03:56 | 2026-02-05 03:17 | 39.1833 | 13.2018 | -20.6408 | 33.1746 | 13.4462 | 0 | 0 | 0 | 26.8742 | -17.5277 | 26.3833 | 18.2333 | 0 |
| 2026-02-05 | 2026-02-06 04:13 | 2026-02-06 03:26 | 46.8833 | 13.7247 | -14.7609 | 38.8639 | 9.0488 | 0 | 0 | 0 | 13.3871 | -5.0769 | 21.8 | 0 | 0 |
| 2026-02-06 | 2026-02-07 04:38 | 2026-02-07 03:44 | 54.4833 | 20.2245 | -18.851 | 24.9945 | 28.1094 | 0 | 0 | 0 | 23.5527 | -17.9553 | 23.55 | 34.3713 | 0 |
| 2026-02-08 | 2026-02-09 03:51 | 2026-02-09 03:01 | 50.45 | 21.5685 | -15.099 | 30.5623 | 13.4111 | 0 | 0 | 0 | 31.7356 | -12.8353 | 9.55 | 6.05 | 0 |
| 2026-02-09 | 2026-02-10 03:48 | 2026-02-10 03:24 | 24.4333 | 13.0348 | -28.0769 | 28.8429 | 10.6359 | 0 | 0 | 0 | 16.8768 | -37.9708 | 8.5667 | 20.8 | 0 |
| 2026-02-10 | 2026-02-11 04:45 | 2026-02-11 03:06 | 99.0667 | 25.6914 | -14.1438 | 19.6258 | 23.1491 | 44.7368 | 0 | 0 | 33.6217 | -15.6229 | 0 | 32.8706 | 48.75 |
| 2026-02-11 | 2026-02-12 03:50 | 2026-02-12 03:09 | 41.35 | 14.7597 | -16.666 | 25.9552 | 17.3081 | 0 | 0 | 0 | 16.6994 | -16.9997 | 1.8167 | 21.7 | 0 |
| 2026-02-12 | 2026-02-13 04:25 | 2026-02-13 03:35 | 49.95 | 24.1281 | -17.6351 | 20.4327 | 23.0299 | 0 | 0 | 0 | 30.66 | -19.2204 | 5.5 | 31.1 | 0 |
| 2026-02-13 | 2026-02-14 04:12 | 2026-02-14 03:24 | 48.2833 | 22.1826 | -18.3582 | 20.9979 | 23.4601 | 0 | 0 | 0 | 27.1242 | -20.1982 | 8.1667 | 28.95 | 0 |

… (more columns in the original file)

**Sheet: Buy Desk path**

| From order file to Buy Desk, minute by minute, straight from the log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No model. For each night: when the order file arrived, then for each job on the order path how long it waited to start and how long it ran. The pieces add up to the finish time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Waits are for a free slot or for another job that must finish first. Runs include any failed first attempt. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch date (night) | Order file arrived | Wait before X\_OMS\_ORDERS | Run X\_OMS\_ORDERS | Wait before F\_LINE\_EVENT | Run F\_LINE\_EVENT | Wait before A\_ITEM\_DAY | Run A\_ITEM\_DAY | Wait before M\_DEMAND\_SIGNAL | Run M\_DEMAND\_SIGNAL | Wait before M\_BUY\_SUGGEST | Run M\_BUY\_SUGGEST | Wait before C\_BUYDESK\_CHECKS | Run C\_BUYDESK\_CHECKS | Wait before P\_BUYDESK | Run P\_BUYDESK |
| 2025-11-02 | 2025-11-02 22:35 | 17.6667 | 16.0667 | 24.3 | 36.95 | 0 | 9.4167 | 0 | 60.2167 | 41.1167 | 39.5 | 0 | 8.05 | 0 | 16.4 |
| 2025-11-03 | 2025-11-03 22:42 | 12.65 | 15.2167 | 19.6333 | 36.6833 | 0 | 10.9167 | 0 | 53.3333 | 40.2 | 38.6833 | 0 | 7.6 | 0 | 15.3 |
| 2025-11-04 | 2025-11-04 22:44 | 13.2833 | 15.6 | 21.7333 | 38.4833 | 0 | 12.7167 | 0 | 53.45 | 43.8667 | 39.5833 | 0 | 7.9833 | 0 | 15.55 |
| 2025-11-05 | 2025-11-05 22:35 | 16.95 | 16.3667 | 24.5 | 36.6167 | 0 | 13.85 | 0 | 59.65 | 65.8667 | 34.8 | 0 | 8.1667 | 0 | 17.7333 |
| 2025-11-06 | 2025-11-06 22:41 | 16.7333 | 17.3333 | 27.7833 | 41.35 | 0 | 16.2 | 0 | 59.6833 | 46.95 | 42.55 | 0 | 8.1167 | 0 | 14.8667 |
| 2025-11-07 | 2025-11-07 22:36 | 17.8167 | 17.1 | 22.4167 | 43.4 | 0 | 17.6167 | 0 | 61.15 | 47.9667 | 42.15 | 0 | 7.9667 | 0 | 15 |
| 2025-11-09 | 2025-11-09 22:36 | 14.95 | 15.0333 | 15.2333 | 34.35 | 0 | 17.95 | 0 | 54.4833 | 50.0833 | 34.5 | 0 | 7.9667 | 0 | 17.0833 |
| 2025-11-10 | 2025-11-10 22:46 | 11.5167 | 16.7167 | 17.6333 | 36.8833 | 0 | 19.8167 | 0 | 57 | 41.95 | 40.3167 | 0 | 8.0333 | 0 | 16.7 |
| 2025-11-11 | 2025-11-12 00:32 | 0 | 16.0333 | 0 | 36.6 | 0 | 22.35 | 0 | 51.35 | 0 | 38.2167 | 0 | 8.35 | 0 | 15.8333 |
| 2025-11-12 | 2025-11-12 22:39 | 14.25 | 17.9333 | 22.2833 | 43.7333 | 0 | 23.1 | 0 | 63.6833 | 41.4833 | 44.7 | 0 | 7.7833 | 0 | 16.25 |
| 2025-11-13 | 2025-11-13 22:46 | 11.7833 | 17.4 | 17.7 | 41.8 | 0 | 24.75 | 0 | 63.6667 | 62.9333 | 42.4 | 0 | 8.1667 | 0 | 15.5667 |
| 2025-11-14 | 2025-11-14 22:37 | 17.0667 | 18.5 | 20.7333 | 43.15 | 0 | 27.3333 | 0 | 61.2667 | 37.2167 | 42.55 | 0 | 7.8333 | 0 | 15.6333 |
| 2025-11-16 | 2025-11-16 22:45 | 11.4833 | 15.45 | 20.2 | 36.4 | 0 | 27.55 | 0 | 53.35 | 27.15 | 35.85 | 0 | 7.85 | 0 | 14.5333 |
| 2025-11-17 | 2025-11-17 22:43 | 14.4333 | 16.05 | 19.1333 | 37.8667 | 0 | 28.9167 | 0 | 52.8833 | 29.3833 | 37.1667 | 0 | 8 | 0 | 16.1 |
| 2025-11-18 | 2025-11-18 22:42 | 13.8167 | 16.3833 | 18.75 | 37.5833 | 0 | 29.1667 | 0 | 53.9667 | 27.1167 | 38.1 | 0 | 8.3 | 0 | 14.3667 |
| 2025-11-19 | 2025-11-19 22:38 | 19.8833 | 15.8167 | 17.8667 | 40.3167 | 0 | 32.1667 | 0 | 55.6 | 27.4833 | 36.6 | 0 | 8.1833 | 0 | 15.2667 |
| 2025-11-20 | 2025-11-20 22:42 | 16.7333 | 19.4833 | 22.2167 | 47.35 | 0 | 34.6167 | 0 | 67.3 | 36.3 | 45.25 | 0 | 8.2333 | 0 | 15.9667 |
| 2025-11-21 | 2025-11-21 22:41 | 17.55 | 18.95 | 25.8167 | 47.3 | 0 | 39.5833 | 0 | 65.8 | 30.5667 | 43.05 | 0 | 8.8333 | 0 | 15.95 |
| 2025-11-23 | 2025-11-23 22:36 | 16.5333 | 18.4833 | 23.9667 | 39.1333 | 0 | 37.8333 | 0 | 58.0167 | 28.0667 | 40.1 | 0 | 8.0167 | 0 | 16.2 |
| 2025-11-24 | 2025-11-24 22:39 | 17.7167 | 17.55 | 24.2667 | 42.0833 | 0 | 39.1667 | 0 | 64.7 | 13.2 | 41.4 | 0 | 7.5333 | 0 | 15.6333 |
| 2025-11-25 | 2025-11-25 22:40 | 17.4667 | 18.35 | 23.0333 | 39.3333 | 0 | 42.7333 | 0 | 60.1 | 10.4667 | 40.2333 | 0 | 8.6 | 0 | 15.8 |
| 2025-11-26 | 2025-11-26 22:42 | 15.5167 | 17.9833 | 24.8 | 42.4333 | 0 | 41.95 | 0 | 61.75 | 31.5 | 42.9667 | 0 | 7.9 | 0 | 16.8833 |
| 2025-11-27 | 2025-11-27 22:36 | 14.3 | 11.9 | 11.9667 | 25.7 | 1.95 | 43.0167 | 8.5667 | 38.2333 | 2.8833 | 28.45 | 0 | 8.5333 | 0 | 16.6833 |
| 2025-11-28 | 2025-11-28 22:37 | 13.9167 | 15.6 | 15.95 | 37.4333 | 0 | 45.4167 | 0 | 54.8333 | 26.95 | 37.8833 | 0 | 8.0667 | 0 | 16.0667 |
| 2025-11-30 | 2025-11-30 22:36 | 15.1667 | 14.3 | 23.6833 | 32.4667 | 0 | 46.35 | 10.6833 | 44.6667 | 0 | 32.8 | 0 | 8 | 0 | 16.2833 |
| 2025-12-01 | 2025-12-01 22:41 | 16.8833 | 17.1 | 21.2 | 38.1 | 0 | 8.7167 | 0 | 57.25 | 48.3333 | 40.8833 | 0 | 8 | 0 | 16.45 |
| 2025-12-02 | 2025-12-02 22:42 | 18.4667 | 17.0833 | 21.4167 | 38.2333 | 0 | 10.8333 | 0 | 58.0833 | 45.8667 | 37.6167 | 0 | 8.1 | 0 | 17.1333 |
| 2025-12-03 | 2025-12-03 22:37 | 15.0833 | 16.45 | 26.5667 | 38.7167 | 0 | 11.5833 | 0 | 58.6833 | 66.85 | 37.9 | 0 | 8.0167 | 0 | 16.6167 |
| 2025-12-04 | 2025-12-04 22:39 | 17.9333 | 17.2 | 18.8667 | 40.4833 | 0 | 14 | 0 | 57.3167 | 47.7667 | 42.6667 | 0 | 8.35 | 0 | 16 |
| 2025-12-05 | 2025-12-05 22:43 | 15.6 | 18.1 | 21.4167 | 45.6333 | 0 | 16.5833 | 0 | 66.6167 | 46.95 | 40.6833 | 0 | 8.3 | 0 | 15.9667 |
| 2025-12-07 | 2025-12-07 22:41 | 14.5333 | 15.0667 | 20.0167 | 34.6167 | 0 | 16.85 | 0 | 53.25 | 56.4 | 37.9667 | 0 | 7.6167 | 0 | 17.05 |
| 2025-12-08 | 2025-12-08 22:42 | 16.1167 | 16.3333 | 23.8667 | 40.55 | 0 | 19.4 | 0 | 59.2333 | 40.2167 | 41.65 | 0 | 8.1833 | 0 | 15.4167 |
| 2025-12-09 | 2025-12-10 00:29 | 0 | 16.85 | 0 | 39.3 | 0 | 21.45 | 0 | 59.8667 | 0 | 42.5333 | 0 | 7.7333 | 0 | 15.9333 |
| 2025-12-10 | 2025-12-10 22:39 | 17.3333 | 18.2333 | 20.2833 | 40.8167 | 0 | 22.3667 | 0 | 65.75 | 38.0833 | 44.45 | 0 | 7.65 | 0 | 16.35 |
| 2025-12-11 | 2025-12-11 22:35 | 20.4 | 19.3333 | 20.3833 | 43.85 | 0 | 25.2 | 0 | 66.65 | 75.3167 | 45.2333 | 0 | 7.8333 | 0 | 15.9333 |
| 2025-12-12 | 2025-12-12 22:37 | 17.7167 | 19.8667 | 23.6 | 48.25 | 0 | 25.8833 | 0 | 71.2333 | 44.8 | 48.1 | 0 | 8.15 | 0 | 15.7667 |
| 2025-12-14 | 2025-12-14 22:40 | 15.5 | 15.65 | 20.1833 | 33.65 | 0 | 29.15 | 0 | 51.7333 | 26.5333 | 36.4167 | 0 | 8.2 | 0 | 16.2 |
| 2025-12-15 | 2025-12-15 22:41 | 12.65 | 24.0333 | 3.8167 | 60.3 | 0 | 42.4667 | 0 | 81.0333 | 63.9 | 59.5667 | 0 | 11.6333 | 0 | 21.8 |
| 2025-12-16 | 2025-12-16 22:35 | 17.2833 | 22.9667 | 3.3667 | 53.9833 | 0 | 42.4667 | 0 | 81.75 | 56.4667 | 55.6667 | 0 | 11.55 | 0 | 22.3833 |
| 2025-12-17 | 2025-12-17 22:46 | 11.05 | 23.1833 | 3.55 | 56.8833 | 0 | 42.6 | 0 | 74.85 | 47.9833 | 52.7167 | 0 | 10.8667 | 0 | 20.6167 |
| 2025-12-18 | 2025-12-18 22:41 | 17.1333 | 18.5667 | 24.75 | 45.5167 | 0 | 32.4667 | 0 | 65.3833 | 29.8333 | 41.5333 | 0 | 8.55 | 0 | 14.5333 |
| 2025-12-19 | 2025-12-19 22:41 | 16.9667 | 19.1333 | 23.0167 | 46.2167 | 0 | 36.55 | 0 | 67.8333 | 30.2833 | 46.7333 | 0 | 7.6667 | 0 | 16.25 |
| 2025-12-21 | 2025-12-21 22:46 | 11.9 | 15.85 | 16.3 | 35.5 | 0 | 38.5333 | 0 | 56.0667 | 47.4833 | 38.2167 | 0 | 7.95 | 0 | 17.3333 |
| 2025-12-22 | 2025-12-22 22:43 | 15.95 | 16.9167 | 18.7 | 39.05 | 0 | 41.1167 | 11.0667 | 58 | 28.25 | 42.45 | 0 | 8.0667 | 0 | 16.1667 |
| 2025-12-23 | 2025-12-23 22:37 | 16.3667 | 16.45 | 24.8 | 38.9833 | 0 | 40.9667 | 2.2667 | 59.0167 | 39.5167 | 41.5167 | 0 | 8.4833 | 0 | 16.0833 |
| 2025-12-24 | 2025-12-24 22:38 | 12.6167 | 12.5333 | 12.9 | 25.75 | 0.3333 | 39.6 | 12.7 | 38.6833 | 0 | 28.5 | 0 | 8.4833 | 0 | 15.6167 |
| 2025-12-25 | 2025-12-25 22:46 | 11.3167 | 13.3833 | 11.7333 | 29.3333 | 0 | 44.2167 | 17.9833 | 39.9833 | 0 | 29.5167 | 0 | 7.3 | 0 | 15.7 |
| 2025-12-26 | 2025-12-26 22:41 | 16.3833 | 15.8333 | 21.6667 | 36.6167 | 0 | 45.2167 | 15 | 53 | 8.0667 | 41.0333 | 0 | 8.1667 | 0 | 15.2 |
| 2025-12-28 | 2025-12-28 22:41 | 15.4167 | 14.2 | 17.0833 | 31.7833 | 0 | 46.15 | 19.0333 | 47.95 | 0 | 35.4833 | 0 | 7.8333 | 0 | 15.95 |
| 2025-12-29 | 2025-12-29 22:40 | 14.75 | 14.4833 | 19.8667 | 36.5167 | 0 | 46.0167 | 12.15 | 48.8833 | 0 | 37.95 | 0 | 8.0333 | 0 | 16.1 |
| 2025-12-30 | 2025-12-30 22:36 | 15 | 14.4667 | 15.5167 | 31.15 | 2.4 | 49.6 | 0 | 45.7833 | 10.5833 | 32.5333 | 0 | 8.1333 | 0 | 17.2167 |
| 2025-12-31 | 2025-12-31 22:36 | 15.6167 | 14.6333 | 23.9833 | 31.7167 | 0 | 52 | 12.4 | 48.15 | 0 | 33.85 | 0 | 7.95 | 0 | 16.0333 |
| 2026-01-01 | 2026-01-01 22:46 | 11.05 | 15.9167 | 18.8167 | 36.15 | 0 | 8.65 | 0 | 53.05 | 45.7333 | 38.45 | 0 | 8.2667 | 0 | 16.5167 |
| 2026-01-02 | 2026-01-02 22:40 | 16.9 | 16.2667 | 21.2667 | 39.0833 | 0 | 9.6333 | 0 | 57.45 | 40.1333 | 36.9667 | 0 | 7.7333 | 0 | 16.15 |
| 2026-01-04 | 2026-01-04 22:35 | 15.8333 | 15.1833 | 15.7333 | 33.3667 | 0 | 11.9667 | 0 | 49.6833 | 66.7167 | 35.1167 | 0 | 8.4167 | 0 | 15.5 |
| 2026-01-05 | 2026-01-05 22:41 | 15.8333 | 16.7667 | 17.6667 | 36.2 | 0 | 13.4167 | 0 | 53.7333 | 41.1333 | 39.55 | 0 | 8.1 | 0 | 16.1 |

… (34 more rows and more columns in the original file)

**Sheet: Storage proof**

| The same jobs, the same data, before and after the move of January 10 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From perf\_by\_job\_night.csv. Averages per night; six-slot trial nights left out. Before = Nov 2 to Jan 9, after = Jan 11 to Feb 13. |   |   |   |   |   |   |   |   |   |   |   |   |
| Waiting per GB is the fair test: it does not move with volume or with how much a job asks for. tempdb got 16 times slower; data files got 40% faster. |   |   |   |   |   |   |   |   |   |   |   |   |
| Job | tempdb GB, before | tempdb GB, after | tempdb wait s, before | tempdb wait s, after | s per GB, before | s per GB, after | Data GB, before | Data GB, after | Data wait s, before | Data wait s, after | s per GB, before | s per GB, after |
| A\_ITEM\_DAY |   |   |   |   |   |   | 53.9842 | 99.0333 | 530.895 | 582.867 | 9.8343 | 5.8856 |
| A\_FILL\_RATE |   |   |   |   |   |   | 31.2246 | 59.1167 | 306.93 | 347.7 | 9.8298 | 5.8816 |
| A\_LANDED\_COST | 2.6439 | 2.66 | 3.3509 | 54.6 | 1.2674 | 20.5263 | 97.5491 | 95.4533 | 958.439 | 563.5 | 9.8252 | 5.9034 |
| A\_PRICE\_WATERFALL | 1.7649 | 1.78 | 2.193 | 36.7 | 1.2425 | 20.618 | 101.767 | 102.08 | 999.719 | 602.967 | 9.8236 | 5.9068 |
| A\_INV\_SNAPSHOT | 28.1895 | 28.43 | 35.4912 | 573.967 | 1.259 | 20.1888 | 75.6018 | 75.3667 | 744.193 | 443.967 | 9.8436 | 5.8908 |
| A\_CUST\_MARGIN | 21.1368 | 21.27 | 26.614 | 430.9 | 1.2591 | 20.2586 | 48.186 | 47.6933 | 473.228 | 282.633 | 9.8209 | 5.9261 |
| A\_GL\_BALANCE |   |   |   |   |   |   | 16.0807 | 16.2333 | 158.561 | 95.7667 | 9.8604 | 5.8994 |
| F\_LINE\_EVENT |   |   |   |   |   |   | 37.9018 | 38.0333 | 372.123 | 224.033 | 9.8181 | 5.8904 |
| F\_CASE\_SCAN |   |   |   |   |   |   | 26.7825 | 27.0733 | 263.123 | 159.6 | 9.8244 | 5.8951 |
| F\_PO\_RECEIPT |   |   |   |   |   |   | 63.9404 | 65.51 | 629.228 | 388.5 | 9.8409 | 5.9304 |
| F\_ONHAND |   |   |   |   |   |   | 16.1842 | 16.28 | 158.895 | 95.8333 | 9.8179 | 5.8866 |
| F\_AP\_INVOICE |   |   |   |   |   |   | 16.0982 | 16.3267 | 158.263 | 96.1333 | 9.8311 | 5.8881 |
| F\_GL |   |   |   |   |   |   | 16.0544 | 16.4467 | 157.719 | 96.9333 | 9.8241 | 5.8938 |
| M\_DEMAND\_SIGNAL | 84.3474 | 85.23 | 106.21 | 1718.4 | 1.2592 | 20.1619 | 27.1386 | 27.1067 | 267.193 | 160.033 | 9.8455 | 5.9038 |
| M\_BUY\_SUGGEST | 22.8807 | 23.08 | 29.0702 | 465.133 | 1.2705 | 20.1531 | 26.9982 | 27.1733 | 266.193 | 160.467 | 9.8596 | 5.9053 |
| M\_SALES | 8.8088 | 8.87 | 11.1053 | 179.8 | 1.2607 | 20.2706 | 21.5526 | 21.55 | 211.456 | 127.267 | 9.8112 | 5.9056 |
| M\_FINANCE | 4.393 | 4.4367 | 5.5439 | 90.7333 | 1.262 | 20.4508 | 21.507 | 21.7367 | 211.719 | 128.167 | 9.8442 | 5.8963 |
| M\_INVENTORY | 5.2912 | 5.3133 | 6.6316 | 106.867 | 1.2533 | 20.1129 | 21.386 | 21.3033 | 210.316 | 125.833 | 9.8343 | 5.9067 |
| M\_FLEET\_LOAD |   | 5.4087 |   | 113.739 |   | 21.0289 |   | 22.2739 |   | 131.348 |   | 5.8969 |
| M\_DRIVER\_HOURS |   | 2.7043 |   | 55.3043 |   | 20.4502 |   | 11.1304 |   | 65.7826 |   | 5.9102 |
| All jobs, total wait / total GB |   |   |   |   | 1.2605 | 20.2184 |   |   |   |   | 9.8317 | 5.9006 |
| File statistics by week, ms per operation (file\_io\_weekly.csv; files weighted by number of operations). The storage review's chart has the data files only. |   |   |   |   |   |   |   |   |   |   |   |   |
| Week starting | Data files, read | Data files, write | tempdb, read | tempdb, write | Log, read | Log, write |   |   |   |   |   |   |
| 2025-11-03 | 6.6023 | 4.1992 | 0.5 | 0.9 | 1.9 | 1.5 |   |   |   |   |   |   |
| 2025-11-10 | 6.3151 | 3.9989 | 0.5 | 0.9 | 2.1 | 1.6 |   |   |   |   |   |   |
| 2025-11-17 | 6.4863 | 4.2057 | 0.5 | 0.9248 | 2.2 | 1.6 |   |   |   |   |   |   |
| 2025-11-24 | 6.4636 | 4.2346 | 0.5 | 0.9 | 2.1 | 1.6 |   |   |   |   |   |   |
| 2025-12-01 | 6.1298 | 4.208 | 0.5 | 0.9 | 2.1 | 1.6 |   |   |   |   |   |   |
| 2025-12-08 | 6.3294 | 4.0992 | 0.5 | 0.9 | 2.2 | 1.6 |   |   |   |   |   |   |
| 2025-12-15 | 6.3714 | 4.0608 | 0.5 | 0.8727 | 2.1 | 1.7 |   |   |   |   |   |   |
| 2025-12-22 | 6.4286 | 4.0632 | 0.5 | 0.9 | 2.4 | 1.6 |   |   |   |   |   |   |
| 2025-12-29 | 6.1595 | 4.121 | 0.5 | 0.9 | 2.2 | 1.6 |   |   |   |   |   |   |
| 2026-01-05 | 6.5155 | 4.1813 | 0.5 | 0.9 | 2.1 | 1.7 |   |   |   |   |   |   |
| 2026-01-12 | 3.8643 | 2.0517 | 9.2886 | 14.6742 | 1 | 0.7 |   |   |   |   |   |   |

… (the rest is in the original file)

## Buy\_Desk\_memo.docx

[Open the file](output/Buy_Desk_memo.docx) · Word document, 119 KB

**To:** Margaret Fields, Director of Enterprise Data  
**Date:** February 18, 2026  
**For:** Josiah Owens and the change board, February 19

**The January storage move and the batch setup are both at fault, and neither alone explains it.** On the ten late mornings from February 4 to 14 the Buy Desk report (P_BUYDESK) finished at 04:09 on average. Without the causes below it would have finished at 03:20.

**The fix costs 34 developer hours and no capital.** Approve CR-0418, CR-0423 and CR-0415, change CR-0421, and decline the other four. **On the \$186,400 Arroyo quote: no.** Let it lapse on February 27.

**If we do nothing, we miss 03:45 every morning through June 30. With the plan, we meet the 95% commitment every month from March.** February is already lost. One date cannot move: CR-0418 fits the maintenance window on Sunday, February 22, and no later one.

#### 1. Why it is late

Minutes of the finish time, average of the ten late mornings:

| **Cause**                                                                                     | **Since** | **Share of the delay** | **Won back if only this is undone** |
|-----------------------------------------------------------------------------------------------|-----------|------------------------|-------------------------------------|
| Four truck-data jobs were put ahead of everything else in the queue                           | Jan 19    | +26.8                  | 13.0                                |
| The database’s scratch space (tempdb) was moved to the slow disk tier                         | Jan 10    | +18.6                  | 24.9                                |
| The monthly divisions in the two largest tables ran out, so nightly jobs reread January       | Feb 1     | +17.2                  | 21.1                                |
| Server patching delayed the order file. One night: 44.7 minutes on the morning of February 11 | Monthly   | +4.5                   | 4.9                                 |
| The data files were moved to faster disks, which helped                                       | Jan 10    | −18.1                  | −18.0                               |
| **Total**                                                                                     |           | **+49.0**              |                                     |

The causes overlap: remove one, and the report may simply wait for another job. I therefore replayed each night with every combination of causes in and out, and gave each cause its average effect. These shares add up. The last column does not, because it removes one cause at a time. Adding the causes in calendar order gives the same 49.0 but a different split (truck jobs 35.7, scratch space 7.0); the workbook shows all three.

**The replay is the proof.** Given only the scheduler’s rules, how long each job ran and when its input arrived, it reproduces all 3,872 job starts on all 90 logged nights to the second. Jerry and Ravi can each check their own part by hand:

- **For Jerry.** M_DEMAND_SIGNAL writes the same 85 GB to scratch space as before the move. It used to wait 1.8 minutes a night for it; now it waits 28.6. Your weekly file statistics agree: scratch reads went from 0.5 to 9.3 ms, writes from 0.9 to 14.7 ms. The storage review’s chart shows the data files only, and about those it is right: waits fell 40%. Scratch loss and data-file gain cancel to within 0.5 minutes.

- **For Ravi.** The build code did not change, but two things around it did. The fleet jobs went in on January 19 at priority 10, when everything else runs at 50 or lower priority. And A_ITEM_DAY reads whatever sits after the last monthly division, which is January 1. On February 13 it read 525,945 rows when February needed 169,995. The line-event table’s last division holds every row loaded since January 1, to within 13 rows in 93.7 million. This one grows every night.

“We were fine before January 10” is not quite right. We missed 4 of 24 mornings in November and 7 of 27 in December, three of those during a trial of six worker slots. Undoing the January changes and nothing more would still miss seven mornings in June.

**One side effect for Finance.** Since February 1 those jobs have also been rewriting January’s daily item and fill-rate figures, which our rules treat as closed. I cannot tell from the logs whether any figure changed. Ravi should compare January with what Finance closed on.

#### 2. The eight change requests

My figures are estimates of minutes off the P_BUYDESK finish. “Alone” is the average on the ten late mornings with only that request in place. “June” is what the request adds to the plan in June, when volume is 23% higher than in early February.

[TABLE]

**Why this order.** Only one change to the database server is allowed per window. The CR-0418 rebuild needs 3 h 58 min on February 22, so it finishes about 04:00. By March 8 it needs 5 h 04 min, and that window has only 4 h 30 min because the clocks go forward. After the freeze it is longer still. If February 22 fails and is rolled back, we need a new method, because no window to June 30 will hold this one.

**Conditions.** CR-0415 needs Jerry’s written exception to the rule against local disk. The reason is sound: scratch space is rebuilt empty at every restart, so there is nothing to copy or protect. CR-0423 must be timed again in QA on February data before release; I have relied on Ravi’s November result that it halves the job.

**Arroyo.** Even at the full 60% the vendor will not guarantee, five of the ten late mornings would still have been late. Five weeks’ delivery and the quarter-end freeze put installation at April 12 at the earliest.

**One more request is needed.** The monthly Windows updates restart the order servers at 22:15 on the second Tuesday. All four times, the order file arrived nearly two hours late. Jerry should raise a change to move those restarts clear of the batch before April 14.

#### 3. Will we meet 03:45?

(picture: P_BUYDESK finish time by morning: logged November to February 14, then forecast to June 30 with and without the plan, against the 03:45 commitment)

| **Month** | **Mornings** | **Missed if we do nothing (average finish)**               | **Missed with the plan (average finish)**               | **95% met with the plan?** |
|-----------|--------------|------------------------------------------------------------|---------------------------------------------------------|----------------------------|
| February  | 24           | 22: Feb 4 to 7, Feb 9 to 14, and all from Feb 16 (04:13)\* | 15: Feb 4 to 7, Feb 9 to 14, and Feb 16 to 20 (03:27)\* | No, 38%                    |
| March     | 26           | All 26 (04:51)                                             | None (02:26)                                            | Yes                        |
| April     | 26           | All 26 (05:27)                                             | 1: April 15 (02:23)                                     | Yes, 96%                   |
| May       | 26           | All 26 (06:14)                                             | 1: May 13 (02:33)                                       | Yes, 96%                   |
| June      | 26           | All 26 (07:11)                                             | 1: June 10 (02:46)                                      | Yes, 96%                   |

\* Average of the mornings from February 16. My log stops on February 14, so February 16 to 18 are forecasts too.

That is 126 of 128 mornings missed if we do nothing and 18 with the plan. The three after February are each the morning after patching; move the patching and they go too. These are estimates from planning’s volumes. Two mornings are close: February 21 (03:41, a 45% chance of missing) and March 11 (03:39, 35%).

**How you will know I am right.** On the night of February 22, A_ITEM_DAY should drop from 57 minutes to about 32. On March 8, M_DEMAND_SIGNAL’s wait for scratch space should drop from about 29 minutes to 2. If either does not happen, stop and recheck before the next step.

#### What I need, and from whom

- **Change board, Thursday.** The decisions in section 2, in that order.

- **Josiah Owens.** Do not sign the Arroyo quote.

- **Ravi Valdez.** Set the priorities on Friday. Compare January’s figures with Finance. Time CR-0423 on February data before March 4.

- **Tariq Murray.** Run the rebuild on February 22 and move tempdb on March 8.

- **Jerry Boudreaux.** Write the local-disk exception before March 8. Raise the change to the monthly restarts.

## scripts/01\_validate.py

[Open the file](output/scripts/01_validate.py) · Python code, 7 KB

```
"""Check the inputs against each other and prove the replay before anything is built on it."""
import sys
from common import *

inp, out = Path(sys.argv[1]), Path(sys.argv[2])
h, p, L = load(inp)
S, M = Sched(inp), Model(p)

# 1. The two logs agree, and the four time columns add up.
parts = p[["cpu_s", "data_read_wait_s", "tempdb_wait_s", "other_wait_s"]].sum(axis=1)
assert (p.elapsed_s == parts).all() and (p.elapsed_s == p.en - p.st).all()

# 2. Replay every logged night from durations and release times only. Every start must match.
rows = []
for d, g in p.groupby("batch_date"):
    dur = g.set_index("job_id").slot_s.to_dict()
    rel = {j: 0 for j in S.clock if j in dur}
    rel["NX010"] = g.set_index("job_id").rel["NX010"]
    slots = 6 if TRIAL[0] <= d <= TRIAL[1] else S.slots
    st, en, rl, _ = replay(dur, rel, S.prio, S.pred, slots)
    a = g.set_index("job_id")
    wrong = sum(st[j] != a.slot_from[j] for j in dur)
    rows.append(dict(batch_date=d, slots=slots, jobs=len(dur), starts_wrong=wrong, order_lines=L[d],
                     file_s=rel["NX010"], finish_s=a.en["NP020"], replay_finish_s=en["NP020"]))
v = pd.DataFrame(rows)
v.to_csv(out / "finish_times.csv", index=False)
print(f"replay: {v.jobs.sum()} job starts on {len(v)} nights, {v.starts_wrong.sum()} differ from the log")
assert v.starts_wrong.sum() == 0

# 3. Partition 26 holds every row since 1 January, which is what the missing boundary does.
inv = pd.read_csv(inp / "partition_inventory.csv")
jan, feb = L["2026-01-01":"2026-01-31"].sum(), L["2026-02-01":].sum()
last = []
for t, k in (("FACT_LINE_EVENT", EVENTS_PER_LINE), ("FACT_CASE_SCAN", SCANS_PER_LINE)):
    q = inv[inv.table_name == t].sort_values("partition_number").iloc[-1]
    last.append(dict(table=t, last_boundary=q.lower_boundary, rows_in_last_partition=q.row_count,
                     rows_expected_jan=jan * k, rows_expected_feb=feb * k))
last = pd.DataFrame(last)
last["difference"] = last.rows_in_last_partition - last.rows_expected_jan - last.rows_expected_feb
last.to_csv(out / "partition_check.csv", index=False)
print(last.to_string(index=False))

# 4. Nightly rows read by the two open-month jobs, against what the calendar month alone would need.
r = p[p.job_id == "NA010"].set_index("batch_date")
f = p[p.job_id == "NA020"].set_index("batch_date")
month = L.groupby(lambda d: d[:7]).cumsum()
year = L["2026-01-01":].cumsum()
o = pd.DataFrame(dict(order_lines=L, lines_month_to_date=month,
                      lines_in_open_partition=year.reindex(L.index).fillna(month).astype(int),
                      item_day_rows=r.rows_processed, item_day_gb=r.data_read_gb, item_day_s=r.elapsed_s,
                      fill_rate_rows=f.rows_processed, fill_rate_gb=f.data_read_gb, fill_rate_s=f.elapsed_s))
o.to_csv(out / "open_month.csv")

# 5. Seconds of waiting per GB, by job, before and after the cutover (trial nights left out).
n = p[~p.batch_date.between(*TRIAL)].copy()
n["era"] = np.where(n.batch_date < CUTOVER, "before", "after")
w = n[n.data_read_gb.gt(0) | n.tempdb_gb.gt(0)].groupby(["job_id", "job_name", "era"]).agg(
    nights=("elapsed_s", "size"), elapsed_s=("elapsed_s", "mean"), read_gb=("data_read_gb", "mean"),
    read_wait_s=("data_read_wait_s", "mean"), temp_gb=("tempdb_gb", "mean"), temp_wait_s=("tempdb_wait_s", "mean"))
w.unstack("era").pipe(lambda x: x.set_axis([f"{a}_{b}" for a, b in x.columns], axis=1)).to_csv(out / "wait_per_gb.csv")
pd.DataFrame([dict(kind=k[0], era=k[1], wait_s_per_gb=x) for k, x in M.rate.items()]).to_csv(out / "rates.csv", index=False)

# 6. File statistics by week and volume, all files weighted by their operation counts.
io = pd.read_csv(inp / "file_io_weekly.csv")
io["group"] = np.select([io.logical_file.str.startswith("tempdev"), io.logical_file == "NDW_LOG"], ["tempdb", "log"], "data files")
io["r"], io["w"] = io.reads * io.avg_read_ms, io.writes * io.avg_write_ms
q = io.groupby(["week_starting", "group"])[["reads", "r", "writes", "w"]].sum()
q = pd.DataFrame(dict(read_ms=q.r / q.reads, write_ms=q.w / q.writes)).unstack("group")
q.columns = [f"{b} {a}" for a, b in q.columns]
q.to_csv(out / "file_io.csv")

# 7. Six-slot trial: logged times over what the same jobs would be expected to take on four slots.
t = p[p.batch_date.between(*TRIAL)]
part = {d: L[d[:7] + "-01":d].sum() for d in L.index}
exp, rd = [], []
for _, x in t.iterrows():
    kind, a, b = M.cpu[x.job_id]
    e = a + b * part[x.batch_date] * M.agg[x.job_id] if kind == "lin" else a * (x.lines / 125000) ** b
    exp.append(e)
    rd.append(x.data_read_gb * M.rate[("read", "old")])
t = t.assign(exp_cpu=exp, exp_read=rd)
# read GB logged in the trial is inflated too, so compare with GB expected from order lines
gb = [M.read[x.job_id] * (part[x.batch_date] * M.agg[x.job_id] if x.job_id in OPEN_MONTH else x.lines) for _, x in t.iterrows()]
t["exp_read"] = np.array(gb) * M.rate[("read", "old")]
cpu6, read6 = t.cpu_s.sum() / t.exp_cpu.sum(), t.data_read_wait_s.sum() / t.exp_read.sum()
rows = []
for d, g in t.groupby("batch_date"):
    dur = {j: M.seconds(j, L[d], part[d], "old", "old") for j in g.job_id}
    rel = {j: 0 for j in S.clock if j in dur}
    rel["NX010"] = g.set_index("job_id").rel["NX010"]
    four = replay(dur, rel, S.prio, S.pred, 4)[1]["NP020"]
    act = g.set_index("job_id").en["NP020"]
    rows.append(dict(batch_date=d, finish_6_slots_s=act, expected_4_slots_s=four, minutes_lost=(act - four) / 60,
                     cpu_factor=cpu6, read_factor=read6))
tr = pd.DataFrame(rows)
tr.to_csv(out / "slot_trial.csv", index=False)
print(f"six-slot trial: processor time x{cpu6:.3f}, read wait x{read6:.3f}, Buy Desk later by {tr.minutes_lost.mean():.1f} min")

# 8. Back-test of the fitted job times against the 87 ordinary nights.
rows = []
for d, g in p.groupby("batch_date"):
    if TRIAL[0] <= d <= TRIAL[1]:
        continue
    pl = L["2026-01-01":d].sum() if d >= "2026-01-01" else part[d]
    era = "new" if d >= CUTOVER else "old"
    dur = {j: M.seconds(j, L[d], pl, era, era) for j in g.job_id}
    rel = {j: 0 for j in S.clock if j in dur}
    a = g.set_index("job_id")
    rel["NX010"] = a.rel["NX010"]
    rows.append(dict(batch_date=d, finish_s=a.en["NP020"], model_finish_s=replay(dur, rel, S.prio, S.pred, 4)[1]["NP020"]))
b = pd.DataFrame(rows)
b["error_min"] = (b.model_finish_s - b.finish_s) / 60
b.to_csv(out / "backtest.csv", index=False)
late = READY_BY["NP020"]
for nm, z in (("all nights", b), ("since 19 Jan", b[b.batch_date >= FLEET_ON])):
    print(f"back-test {nm}: {len(z)} nights, mean error {z.error_min.mean():+.1f} min, mean absolute error "
          f"{z.error_min.abs().mean():.1f} min, late {sum(z.finish_s > late)} logged / {sum(z.model_finish_s > late)} modelled")

pd.DataFrame([dict(job_id=j, job_name=S.name[j], on_buydesk_path=j in S.buydesk_chain, cpu_form=M.cpu[j][0],
                   cpu_a=M.cpu[j][1], cpu_b=M.cpu[j][2], read_gb_per_unit=M.read[j], tempdb_gb_per_line=M.temp[j],
                   other_share=M.other[j], cpu_residual_sd=M.sd[j]) for j in S.jobs]).to_csv(out / "job_model.csv", index=False)
```

## scripts/02\_causes.py

[Open the file](output/scripts/02_causes.py) · Python code, 7 KB

```
"""Split the finish time of P_BUYDESK by cause, night by night, and price each change request
on the ten late nights of 3-13 February."""
import sys
from itertools import combinations
from math import factorial
from common import *

inp, out = Path(sys.argv[1]), Path(sys.argv[2])
h, p, L = load(inp)
S, M = Sched(inp), Model(p)
CAUSES = {"tempdb": "tempdb on the slow tier", "data": "data files on faster disks", "fleet": "fleet jobs ahead of the Buy Desk",
          "boundary": "missing month boundary", "file": "late order file after server patching", "retry": "failed jobs and retries"}
C = list(CAUSES)
CALENDAR = ["tempdb", "data", "fleet", "boundary", "file", "retry"]
k_read = M.rate[("read", "old")] / M.rate[("read", "new")]
TEN = ("2026-02-03", "2026-02-13")


def night(d, on, prio=None, slots=4, hold=False, scale=None, read_factor=1.0, full=False):
    """Replay night d from its logged job times, keeping only the causes in `on`."""
    g = p[p.batch_date == d]
    feb = L[GAP_ON:d].sum() / L["2026-01-01":d].sum() if d >= GAP_ON else 1.0
    dur = {}
    for r in g.itertuples():
        j = r.job_id
        if j in FLEET and "fleet" not in on:
            continue
        cpu, read, temp, other = r.cpu_s, r.data_read_wait_s, r.tempdb_wait_s, r.other_wait_s
        if j in OPEN_MONTH and "boundary" not in on and feb < 1:
            _, a, b = M.cpu[j]
            cpu2 = cpu * (a + b * r.rows_processed * feb) / (a + b * r.rows_processed)
            other *= (cpu2 + read * feb) / (cpu + read)
            cpu, read = cpu2, read * feb
        if "data" not in on:
            read *= k_read
        if "tempdb" not in on:
            temp = r.tempdb_gb * M.rate[("temp", "old")]
        s = cpu + read * read_factor + temp + other
        s *= (scale or {}).get(j, (scale or {}).get("*", 1.0))
        dur[j] = s + (r.slot_s - r.elapsed_s if "retry" in on else 0)
    file_s = g[g.job_id == "NX010"].rel.iloc[0]
    rel = {j: 0 for j in S.clock if j in dur}
    rel["NX010"] = file_s if "file" in on or file_s < 3600 else M.file_normal
    pred = S.pred
    if hold:
        pred = {**S.pred, "NX120": ["NP020"]}
    st, en, rl, why = replay(dur, rel, prio or S.prio, pred, slots)
    return (st, en, rl, why, dur, rel) if full else en["NP020"]


# ---- causes, every night since the cutover -------------------------------------------------
rows = []
n = len(C)
for d in L.index[L.index >= CUTOVER]:
    V = {frozenset(c): night(d, set(c)) for k in range(n + 1) for c in combinations(C, k)}
    every, none = frozenset(C), frozenset()
    act = p[(p.batch_date == d) & (p.job_id == "NP020")].en.iloc[0]
    assert abs(V[every] - act) < 1e-6
    r = dict(batch_date=d, finish_s=act, without_causes_s=V[none])
    for c in C:
        r[c] = sum(factorial(len(s)) * factorial(n - len(s) - 1) / factorial(n) * (V[s | {c}] - V[s]) for s in V if c not in s) / 60
    for c in C:
        r[c + "_undone_alone"] = (V[every] - V[every - {c}]) / 60
    cur = none
    for c in CALENDAR:
        r[c + "_calendar_order"] = (V[cur | {c}] - V[cur]) / 60
        cur = cur | {c}
    r["check"] = sum(r[c] for c in C) - (act - V[none]) / 60
    assert abs(r["check"]) < 1e-6
    rows.append(r)
a = pd.DataFrame(rows)
a.to_csv(out / "causes.csv", index=False)
for nm, lo, hi in (("11-18 Jan", CUTOVER, "2026-01-18"), ("19-30 Jan", FLEET_ON, "2026-01-30"), ("ten late nights", *TEN)):
    x = a[a.batch_date.between(lo, hi)]
    print(f"{nm} ({len(x)}): finish {hhmm(x.finish_s.mean())}, without causes {hhmm(x.without_causes_s.mean())};",
          "; ".join(f"{c} {x[c].mean():+.1f} (alone {x[c + '_undone_alone'].mean():+.1f}, calendar {x[c + '_calendar_order'].mean():+.1f})" for c in C))

# ---- plain ledger: order-file path, straight from the logs ---------------------------------
PATH = ["NX010", "NF010", "NA010", "NM010", "NM020", "NP010", "NP020"]
rows = []
for d, g in p.groupby("batch_date"):
    g = g.set_index("job_id")
    r, prev = dict(batch_date=d, file_s=g.rel["NX010"]), g.rel["NX010"]
    for j in PATH:
        r["wait_before_" + j] = g.slot_from[j] - prev
        r["run_" + j] = g.slot_s[j]
        prev = g.en[j]
    r["finish_s"] = prev
    r["tempdb_wait_on_path"] = g.tempdb_wait_s[PATH].sum()
    r["read_wait_on_path"] = g.data_read_wait_s[PATH].sum()
    rows.append(r)
pd.DataFrame(rows).to_csv(out / "path_ledger.csv", index=False)

# ---- each change request, replayed on the ten late nights ----------------------------------
tr = pd.read_csv(out / "slot_trial.csv")
cpu6, read6 = tr.cpu_factor.iloc[0], tr.read_factor.iloc[0]
ahead = {j: (5 if j in S.buydesk_chain else q) for j, q in S.prio.items()}
EVERY = set(C)


def slots_case(d, slots):
    """Slow-down measured at 6 slots. At 8 it is stretched on the trial's finding that the
    server gets through no more work in total: jobs run 8/6 as long again."""
    g = p[p.batch_date == d]
    up = 1.0 if slots == 6 else slots / 6
    dur = {r.job_id: r.cpu_s * cpu6 * up + r.data_read_wait_s * read6 * up + r.tempdb_wait_s + r.other_wait_s * cpu6 * up
           + r.slot_s - r.elapsed_s for r in g.itertuples()}
    rel = {j: 0 for j in S.clock if j in dur}
    rel["NX010"] = g[g.job_id == "NX010"].rel.iloc[0]
    return replay(dur, rel, S.prio, S.pred, slots)[1]


def both(x):
    return x[1]["NP020"], x[1]["NP060"], x[1]["NP050"]


rows = []
for d in L.index[(L.index >= TEN[0]) & (L.index <= TEN[1])]:
    k = dict(full=True)
    s6, s8 = slots_case(d, 6), slots_case(d, 8)
    cases = {
        "as logged": both(night(d, EVERY, **k)),
        "CR-0412 all-flash, full 60% on data files": both(night(d, EVERY, read_factor=0.4, **k)),
        "CR-0415 tempdb back to local NVMe": both(night(d, EVERY - {"tempdb"}, **k)),
        "CR-0416 at 6 slots (measured slow-down)": (s6["NP020"], s6["NP060"], s6["NP050"]),
        "CR-0416 at 8 slots (estimate)": (s8["NP020"], s8["NP060"], s8["NP050"]),
        "CR-0418 month boundaries": both(night(d, EVERY - {"boundary"}, **k)),
        "CR-0419 A_INV_SNAPSHOT at 35%": both(night(d, EVERY, scale={"NA050": 0.35}, **k)),
        "CR-0421 as written: fleet waits for P_BUYDESK": both(night(d, EVERY, hold=True, **k)),
        "CR-0421 as changed: Buy Desk path at priority 5": both(night(d, EVERY, prio=ahead, **k)),
        # every source closes its day at 22:30 and the order file follows, so no release time moves
        "CR-0422 calendar start 21:45": both(night(d, EVERY, **k)),
        "CR-0423 A_PRICE_WATERFALL at 50%": both(night(d, EVERY, scale={"NA040": 0.5}, **k)),
        "Plan: 0418 + 0421 changed + 0423 + 0415": both(night(d, EVERY - {"boundary", "tempdb"}, prio=ahead, scale={"NA040": 0.5}, **k)),
    }
    for c, (b, disp, inv) in cases.items():
        rows.append(dict(batch_date=d, case=c, buydesk_s=b, dispatch_s=disp, inventory_s=inv))
q = pd.DataFrame(rows)
q.to_csv(out / "requests_ten_nights.csv", index=False)
base = q[q.case == "as logged"].set_index("batch_date")
print("\nMean change on the ten late nights, minutes (minus = earlier)")
for c, g in q.groupby("case", sort=False):
    g = g.set_index("batch_date")
    print(f"  {c:50} Buy Desk {((g.buydesk_s - base.buydesk_s) / 60).mean():+6.1f} -> {hhmm(g.buydesk_s.mean())}"
          f"  late {sum(g.buydesk_s > READY_BY['NP020']):2}/10  dispatch {hhmm(g.dispatch_s.mean())} missed {sum(g.dispatch_s > READY_BY['NP060'])}"
          f"  inventory {((g.inventory_s - base.inventory_s) / 60).mean():+6.1f}")
```

## scripts/03\_forecast.py

[Open the file](output/scripts/03_forecast.py) · Python code, 10 KB

```
"""Forecast every batch night from 15 February to 29 June 2026, with and without the plan,
and test which maintenance windows can hold the partition rebuild."""
import sys
import openpyxl
from common import *

inp, out = Path(sys.argv[1]), Path(sys.argv[2])
TRIES = int(sys.argv[3]) if len(sys.argv) > 3 else 1000
h, p, L = load(inp)
S, M = Sched(inp), Model(p)
LATE = READY_BY["NP020"]

# The plan. Each date is the first batch night that runs with the change in place.
PRIORITY_ON = "2026-02-20"  # CR-0421 as changed, Friday
BOUNDARY_ON = "2026-02-22"  # CR-0418, Sunday window, that night's batch
PRICE_ON = "2026-03-04"  # CR-0423, Wednesday release
TEMPDB_ON = "2026-03-08"  # CR-0415, Sunday window, that night's batch
PATCH_MOVED = "2026-04-01"  # added action: first patch night after the freeze is 14 April
PATCH = [d.strftime("%Y-%m-%d") for d in pd.date_range("2026-02-15", "2026-06-29", freq="WOM-2TUE")]
trial = pd.read_csv(out / "slot_trial.csv")
# eight slots: the six-slot slow-down, stretched by 8/6 because the trial moved no more work in total
SLOW8_CPU, SLOW8_READ = trial.cpu_factor.iloc[0] * 8 / 6, trial.read_factor.iloc[0] * 8 / 6
ahead = {j: (5 if j in S.buydesk_chain else q) for j, q in S.prio.items()}

# ---- order lines per night: planning's week, split by the last six full weeks --------------
ws = openpyxl.load_workbook(inp / "order_volume_forecast.xlsx", data_only=True)["Weekly order lines"]
weeks = [(r[0].value, r[1].value) for r in ws.iter_rows(min_row=5) if hasattr(r[0].value, "year")]
x = pd.DataFrame(dict(lines=L, d=pd.to_datetime(L.index)), index=L.index)
x["dow"] = (x.d.dt.weekday + 1) % 7
x["week"] = x.d - pd.to_timedelta(x.dow, unit="D")
six = x[x.week >= "2026-01-04"].pivot(index="week", columns="dow", values="lines")
share = six.div(six.sum(axis=1), axis=0)
split_sd = (share / share.mean() - 1).stack().std()
split = (share.mean() / share.mean().sum()).values
pd.DataFrame(dict(night=["Sun", "Mon", "Tue", "Wed", "Thu", "Fri"], share=split)).to_csv(out / "weekday_split.csv", index=False)
F, week_of = {}, {}
for w, v in weeks:
    for i in range(6):
        d = (pd.Timestamp(w) + pd.Timedelta(days=i)).strftime("%Y-%m-%d")
        if "2026-02-15" <= d <= "2026-06-29":
            F[d], week_of[d] = v * split[i], w


def settings(d, case):
    """What is in place on batch night d."""
    plan = case != "nothing"
    off = {"plan without 0423": "0423", "plan without 0415": "0415", "plan without 0421": "0421", "plan without 0418": "0418"}.get(case)
    return dict(
        fleet=True,
        gap=not (plan and d >= BOUNDARY_ON and off != "0418"),
        temp="old" if plan and d >= TEMPDB_ON and off != "0415" else "new",
        prio=ahead if plan and d >= PRIORITY_ON and off != "0421" else S.prio,
        price=0.5 if plan and d >= PRICE_ON and off != "0423" else 1.0,
        snapshot=0.35 if case == "plan plus 0419" and d >= "2026-04-22" else 1.0,
        slots=8 if case == "plan plus 0416" and d >= "2026-02-20" else S.slots,
        read_factor=0.4 if case in ("plan plus flash", "flash only") and d >= "2026-04-12" else 1.0,
        patch_moved=case == "plan plus patch move" and d >= PATCH_MOVED)


def settings_case(d, case):
    if case == "undo January":  # old tempdb drives, boundaries in place, no fleet jobs, from 16 February
        s = settings(d, "nothing")
        s.update(gap=False, temp="old", fleet=False)
        return s
    if case == "flash only":
        s = settings(d, "nothing")
        s["read_factor"] = 0.4 if d >= "2026-04-12" else 1.0
        return s
    return settings(d, case)


_cache = {}


def open_lines(lines):
    """Order lines held in the open event partition on each night: since 1 January, or month to date."""
    if id(lines) not in _cache:
        _cache.clear()
        k = pd.Series(lines).sort_index()["2026-01-01":]
        _cache[id(lines)] = dict(gap=k.cumsum().to_dict(), month=k.groupby(lambda d: d[:7]).cumsum().to_dict(), keep=lines)
    return _cache[id(lines)]


def run(d, s, lines, noise=None):
    part = open_lines(lines)["gap" if s["gap"] else "month"][d]
    dur = {}
    cpu_f, read_f = (SLOW8_CPU, SLOW8_READ * s["read_factor"]) if s["slots"] == 8 else (1.0, s["read_factor"])
    for i, j in enumerate(S.jobs):
        if j in FLEET and not s["fleet"]:
            continue
        sec = M.seconds(j, lines[d], part, "new", s["temp"], read_f, cpu_f)
        sec *= s["price"] if j == "NA040" else s["snapshot"] if j == "NA050" else 1.0
        if noise:
            sec *= noise["job"][i]
            if noise["fail"][i] < FAIL_P:
                sec += FAIL_SHARE * sec + 120
        dur[j] = sec
    rel = {j: 0 for j in S.clock if j in dur}
    patched = d in PATCH and not s["patch_moved"]
    rel["NX010"] = noise["patch" if patched else "file"] if noise else (M.file_patch if patched else M.file_normal)
    return replay(dur, rel, s["prio"], S.pred, s["slots"])[1]


hist = {d: float(v) for d, v in L.items()}
central = {**hist, **F}
CASES = ["nothing", "plan", "plan plus patch move", "plan without 0418", "plan without 0421", "plan without 0423",
         "plan without 0415", "plan plus flash", "plan plus 0419", "plan plus 0416", "flash only", "undo January"]
rows = []
for case in CASES:
    for d in F:
        en = run(d, settings_case(d, case), central)
        rows.append(dict(case=case, batch_date=d, order_lines=F[d], patch_night=d in PATCH, **{q: en.get(q, np.nan) for q in READY_BY}))
r = pd.DataFrame(rows)
r["morning"] = r.batch_date.map(morning)
r["month"] = r.morning.dt.strftime("%Y-%m")
r["late"] = r.NP020 > LATE
r.to_csv(out / "forecast.csv", index=False)

# what A_ITEM_DAY should take on the first night after the rebuild: the test of CR-0418
d = BOUNDARY_ON
m_lines = sum(v for k, v in central.items() if d[:7] + "-01" <= k <= d)
chk = M.seconds("NA010", central[d], m_lines) / 60
pd.DataFrame([dict(batch_date=d, item_day_min=chk)]).to_csv(out / "next_check.csv", index=False)

# ---- the same forecast with volumes 4% above planning's figure ------------------------------
high = {**hist, **{d: v * 1.04 for d, v in F.items()}}
s4 = []
for case in ("plan", "plan without 0423", "plan plus patch move"):
    for d in F:
        e = run(d, settings_case(d, case), high)["NP020"]
        s4.append(dict(case=case, batch_date=d, morning=morning(d), finish_s=e, late=e > LATE))
s4 = pd.DataFrame(s4)
s4.to_csv(out / "forecast_plus4pct.csv", index=False)

# ---- chance of a miss: replay each night many times with the scatter seen in the logs -------
fail = h[h.status == "FAILED"].merge(p[["job_id", "batch_date", "elapsed_s"]], on=["job_id", "batch_date"])
FAIL_P = len(fail) / len(p)
FAIL_SHARE = ((fail.en - fail.st) / fail.elapsed_s).mean()
fx = p[p.job_id == "NX010"].rel
normal, patchy = fx[fx < 3600].values, fx[fx >= 3600].values
sd = np.array([M.sd[j] for j in S.jobs])
VOL_SD = 0.04 / 1.7317  # "within 4% for 11 of 12 weeks" read as a normal spread
rng = np.random.default_rng(20260218)
MC = ["nothing", "plan", "plan plus patch move", "plan without 0423"]
miss = {(c, d): 0 for c in MC for d in F}
months = {c: [] for c in MC}
for t in range(TRIES):
    wk = {w: rng.normal(1, VOL_SD) for w, _ in weeks}
    lines = {**hist, **{d: v * wk[week_of[d]] * rng.normal(1, split_sd) for d, v in F.items()}}
    count = {c: {} for c in MC}
    for d in F:
        noise = dict(job=np.exp(rng.normal(0, sd)), fail=rng.random(len(S.jobs)), file=rng.choice(normal), patch=rng.choice(patchy))
        for c in MC:
            lateness = run(d, settings_case(d, c), lines, noise)["NP020"] > LATE
            miss[c, d] += lateness
            m = morning(d).strftime("%Y-%m")
            count[c][m] = count[c].get(m, 0) + lateness
    for c in MC:
        months[c].append(count[c])
pr = pd.DataFrame([dict(case=c, batch_date=d, chance_late=k / TRIES) for (c, d), k in miss.items()])
pr.to_csv(out / "chance_late.csv", index=False)
mm = []
for c in MC:
    z = pd.DataFrame(months[c])
    for m in z:
        allowed = 1  # 24 or 26 mornings a month: one miss keeps 95%, two do not
        mm.append(dict(case=c, month=m, expected_misses=z[m].mean(), chance_month_meets_95pct=(z[m] <= allowed).mean()))
mm = pd.DataFrame(mm)
mm.to_csv(out / "chance_by_month.csv", index=False)

# ---- can the rebuild fit the window? ---------------------------------------------------------
BASE_MIN = 3 * 60 + 25  # QA rebuild at the 13 February row counts
base_lines = L["2026-01-01":"2026-02-13"].sum()
wins = []
wb = openpyxl.load_workbook(inp / "change_requests.xlsx", data_only=True)["Windows"]
for c in wb.iter_rows(min_row=2, values_only=True):
    day = pd.Timestamp(c[0])
    lines_by = base_lines + sum(v for d, v in F.items() if d < day.strftime("%Y-%m-%d"))
    a = pd.Timestamp(day).tz_localize(TZ)
    b = (pd.Timestamp(day) + pd.Timedelta(hours=5, minutes=30)).tz_localize(TZ)
    usable = (b - a).total_seconds() / 60  # real minutes from 00:00 to 05:30, clock change included
    need = BASE_MIN * lines_by / base_lines
    wins.append(dict(window=day.date(), order_lines_since_1_jan=round(lines_by), rows_to_rebuild=round(lines_by * 32),
                     rebuild_min=need, usable_min=usable, spare_min=usable - need, fits=need <= usable))
wins = pd.DataFrame(wins)
wins.to_csv(out / "windows.csv", index=False)
print(wins.to_string(index=False))

# ---- summary ----------------------------------------------------------------------------------
for c in CASES:
    z = r[r.case == c]
    g = z.groupby("month")
    print(f"\n{c}: {int(z.late.sum())} late;", "; ".join(f"{m} {int(k.late.sum())}/{len(k)} mean {hhmm(k.NP020.mean())} latest {hhmm(k.NP020.max())}" for m, k in g))
    if z.late.sum() < 45:
        print("   late mornings:", ", ".join(z[z.late].morning.dt.strftime("%d %b")))
    print("   latest of the others:", {S.name[q]: hhmm(z[q].max()) for q in READY_BY if q != "NP020" and z[q].notna().any()}, "missed", {S.name[q]: int((z[q] > READY_BY[q]).sum()) for q in READY_BY})
print("\nVolumes 4% over plan:", {c: ", ".join(g[g.late].morning.dt.strftime("%d %b")) for c, g in s4.groupby("case")})
print(mm.round(2).to_string(index=False))
```

## scripts/04\_workbook.py

[Open the file](output/scripts/04_workbook.py) · Python code, 41 KB

```
"""Write the workbook from the result files. Totals, averages and counts are live formulas."""
import sys
import openpyxl
from openpyxl.chart import LineChart, Reference
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as CL
from common import *

inp, out, dest = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
S = Sched(inp)
R = lambda f: pd.read_csv(out / f)
wb = openpyxl.Workbook()
wb.remove(wb.active)
HEAD, FILL = Font(name="Calibri", bold=True, color="FFFFFF"), PatternFill("solid", fgColor="1F3A4D")
PALE, LATEF = PatternFill("solid", fgColor="E8EEF2"), PatternFill("solid", bgColor="F6CFC7")
THIN = Border(bottom=Side(style="thin", color="C9D3DA"))


def stamp(batch_date, sec):
    """Seconds after 22:30 on the batch date, as a date and time Excel understands."""
    return (pd.Timestamp(batch_date) + pd.Timedelta(hours=22, minutes=30) + pd.Timedelta(seconds=round(float(sec)))).to_pydatetime()


def short(d):
    d = pd.Timestamp(d)
    return f"{d:%b} {d.day}"


def day(d):
    return pd.Timestamp(d).to_pydatetime()


def sheet(name, title, notes, widths):
    ws = wb.create_sheet(name)
    ws["A1"] = title
    ws["A1"].font = Font(name="Calibri", bold=True, size=14)
    for i, n in enumerate(notes):
        ws.cell(2 + i, 1, n).font = Font(name="Calibri", italic=True, color="44525C")
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[CL(i)].width = w
    ws.sheet_view.showGridLines = False
    ws.page_setup.orientation, ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = "landscape", 1, 0
    ws.sheet_properties.pageSetUpPr = openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)
    return ws


def header(ws, row, names, freeze=None):
    for i, n in enumerate(names, 1):
        c = ws.cell(row, i, n)
        c.font, c.fill = HEAD, FILL
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if i == 1 else "center")
    ws.row_dimensions[row].height = 64
    if freeze:
        ws.freeze_panes = freeze
        ws.print_title_rows = f"{row}:{row}"


def put(ws, row, vals, fmts=(), bold=False, fill=None):
    for i, v in enumerate(vals, 1):
        if isinstance(v, np.generic):
            v = v.item()
        c = ws.cell(row, i, v)
        c.border = THIN
        if i <= len(fmts) and fmts[i - 1]:
            c.number_format = fmts[i - 1]
        if i > 1 and isinstance(v, str) and (not v.startswith("=") or v.startswith(("=TEXT", '=IF(F', "=IF(E", "=IF(I", "=IF(M")) and ('"yes"' in v or "TEXT" in v)):
            c.alignment = Alignment(horizontal="left", indent=1)
        if bold:
            c.font = Font(name="Calibri", bold=True)
        if fill:
            c.fill = fill


D, T, N0, N1 = "ddd mmm d, yyyy", "hh:mm:ss", "#,##0", "0.0"
PM = '+0.0;-0.0;0.0'
memo = []  # (memo statement, formula, number format, where)

# ================= Finish by night =================
ft, bt, lg = R("finish_times.csv"), R("backtest.csv").set_index("batch_date"), None
ws = F1 = sheet("Finish by night", "P_BUYDESK finish time, every logged night", [
    "From job_run_history.csv, converted from UTC to local time. A morning is late when P_BUYDESK ends after 03:45:00.",
    "Replay = finish time worked out again from job lengths and release times only. It matches the log to the second on every night.",
    "Model = finish time from the fitted job lengths used for the forecast. The three six-slot trial nights are not modelled."],
    [17, 17, 9, 12, 12, 12, 13, 9, 12, 10, 12, 12])
header(ws, 6, ["Batch date (night)", "Morning read", "Month of morning", "Order lines", "Order file arrived", "P_BUYDESK finished",
               "Minutes after 03:45", "Late?", "Replay finish", "Job starts that differ", "Model finish", "Model error, min"], "C7")
for i, r in enumerate(ft.itertuples(), 7):
    m = bt.model_finish_s.get(r.batch_date)
    put(ws, i, [day(r.batch_date), f"=A{i}+1", f'=TEXT(B{i},"yyyy-mm")', r.order_lines, stamp(r.batch_date, r.file_s), stamp(r.batch_date, r.finish_s),
                f"=(F{i}-B{i}-TIME(3,45,0))*1440", f'=IF(ROUND(G{i}*60,0)>0,1,0)', stamp(r.batch_date, r.replay_finish_s), r.starts_wrong,
                stamp(r.batch_date, m) if m is not None else "trial", f'=IF(ISNUMBER(K{i}),(K{i}-F{i})*1440,"")'],
        [D, D, None, N0, T, T, PM, "0", T, "0", T, PM])
e1 = 6 + len(ft)
ws.conditional_formatting.add(f"A7:H{e1}", FormulaRule(formula=["$H7=1"], fill=LATEF))
row1 = {r.batch_date: i for i, r in enumerate(ft.itertuples(), 7)}

# ================= Causes by night =================
ca = R("causes.csv")
K = ["tempdb", "data", "fleet", "boundary", "file", "retry"]
KN = {"tempdb": "tempdb moved to the slow disk tier", "data": "Data files moved to faster disks", "fleet": "Fleet jobs at priority 10",
      "boundary": "Month boundaries ran out at January 1", "file": "Order file late after server patching", "retry": "Failed jobs and retries"}
ws = C1 = sheet("Causes by night", "Minutes of the P_BUYDESK finish time that belong to each cause", [
    "Each night was replayed with every combination of the six causes left in or taken out (64 replays a night), using that night's own job times.",
    "A cause's share is its average effect across all the combinations (the Shapley value), so the shares add up to the whole delay and do not depend on the order of counting.",
    "'If undone alone' is the other useful question: how much earlier the night would have finished had only that cause been absent. Causes overlap, so this column does not add up.",
    "'Calendar order' adds the causes in the order they happened. The total is the same; the split moves because jobs overlap. Minus = earlier."],
    [26, 12, 13, 13] + [13] * 22)
hd = ["Batch date (night)", "Finished", "Finish with none of the causes", "Delay, min"] + [KN[k] for k in K] + ["Check: shares less delay"] + \
     ["If undone alone: " + KN[k] for k in K] + ["Calendar order: " + KN[k] for k in K]
header(ws, 14, hd, "B15")
ws.row_dimensions[14].height = 80
for i, r in enumerate(ca.to_dict("records"), 15):
    put(ws, i, [day(r["batch_date"]), stamp(r["batch_date"], r["finish_s"]), stamp(r["batch_date"], r["without_causes_s"]), f"=(B{i}-C{i})*1440"]
        + [r[k] for k in K] + [f"=ROUND(SUM(E{i}:J{i})-D{i},1)"] + [r[k + "_undone_alone"] for k in K] + [r[k + "_calendar_order"] for k in K],
        [D, T, T, PM] + [PM] * 19)
ce = 14 + len(ca)
header(ws, 7, ["Average"] + hd[1:])
ws.row_dimensions[7].height = 80
groups = [("January 11 to 18: new storage only", "2026-01-11", "2026-01-18"),
          ("January 19 to 30: fleet jobs added", "2026-01-19", "2026-01-30"),
          ("February 1 to 13: boundaries run out", "2026-02-01", "2026-02-13"),
          ("The ten late nights, February 3 to 13", "2026-02-03", "2026-02-13")]
for g, (nm, lo, hi) in enumerate(groups, 8):
    a, b = [15 + int(x) for x in (ca.index[ca.batch_date >= lo][0], ca.index[ca.batch_date <= hi][-1])]
    vals = [nm] + [f"=AVERAGE({c}{a}:{c}{b})-AVERAGE($A{a}:$A{b})-1" if c in "BC" else f"=AVERAGE({c}{a}:{c}{b})" for c in (CL(k) for k in range(2, 24))]
    put(ws, g, vals, [None, T, T, PM] + [PM] * 19, bold=g == 11, fill=PALE if g == 11 else None)
    ws.cell(g, 1).alignment = Alignment(wrap_text=True)
    ws.row_dimensions[g].height = 32
TENROW = 11
memo += [("Average finish on the ten late mornings", f"='Causes by night'!B{TENROW}", "hh:mm", "Causes by night"),
         ("Average finish on the same mornings with none of the causes", f"='Causes by night'!C{TENROW}", "hh:mm", "Causes by night"),
         ("Delay explained, minutes", f"='Causes by night'!D{TENROW}", N1, "Causes by night")]
for i, k in enumerate(K[:5]):
    memo.append((f"Share: {KN[k]}", f"='Causes by night'!{CL(5 + i)}{TENROW}", PM, "Causes by night"))
memo.append(("Share: storage move as a whole (tempdb plus data files)", f"='Causes by night'!E{TENROW}+'Causes by night'!F{TENROW}", PM, "Causes by night"))
for i, k in enumerate(K[:5]):
    memo.append((f"Undone alone, minutes recovered: {KN[k]}", f"='Causes by night'!{CL(12 + i)}{TENROW}", PM, "Causes by night"))
r10 = 15 + int(ca.index[ca.batch_date == "2026-02-10"][0])
memo += [("Calendar order: tempdb", f"='Causes by night'!R{TENROW}", PM, "Causes by night"), ("Calendar order: fleet jobs", f"='Causes by night'!T{TENROW}", PM, "Causes by night")]
memo.append(("Late order file, morning of February 11 alone", f"='Causes by night'!I{r10}", N1, "Causes by night"))

# ================= Change requests, summary =================
q = R("requests_ten_nights.csv")
cases = list(dict.fromkeys(q.case))
ten = sorted(q.batch_date.unique())
fc, ch = R("forecast.csv"), R("chance_late.csv")
WR = sheet("Requests by night", "Each change request replayed on the ten late nights", [
    "P_BUYDESK finish had only that change been in place, from each night's own job times. Average change is against 'as logged'; minus = earlier.",
    "Estimates, not measurements: 60% off data-file waits is the most the quote claims; 35% and 50% of run time are the QA prototype figures;",
    "eight slots stretches the slow-down measured at six slots in December (sheet 'Slot trial') by 8/6. CR-0422 moves nothing because every source closes at 22:30."],
    [50] + [11] * 10 + [12, 13, 10, 14, 16])
header(WR, 6, ["Case"] + [f"Night of {short(d)}" for d in ten] + ["Average finish", "Average change, min", "Late, of 10", "P_DISPATCH missed (05:00)", "P_INVENTORY change, min"], "B7")
for i, c in enumerate(cases, 7):
    z = q[q.case == c].set_index("batch_date")
    b0 = q[q.case == cases[0]].set_index("batch_date")
    put(WR, i, [c] + [(z.buydesk_s[d] - 5400) / 86400 for d in ten] + [f"=AVERAGE(B{i}:K{i})", f"=(L{i}-L$7)*1440", f"=COUNTIF(B{i}:K{i},\">\"&TIME(3,45,0)+0.000001)",
        int((z.dispatch_s > READY_BY["NP060"]).sum()), (z.inventory_s - b0.inventory_s).mean() / 60], [None] + [T] * 10 + [T, PM, "0", "0", PM])
WR.conditional_formatting.add(f"B7:K{6 + len(cases)}", FormulaRule(formula=["B7>TIME(3,45,0)+0.000001"], fill=LATEF))
rw = {c: i for i, c in enumerate(cases, 7)}
find = lambda s: next(i for c, i in rw.items() if c.startswith(s))

# ================= Forecast by night =================
FC = {"nothing": "Do nothing", "plan": "Plan", "plan plus patch move": "Plan, patching moved"}
piv = fc.pivot(index="batch_date", columns="case", values="NP020")
chp = ch.pivot(index="batch_date", columns="case", values="chance_late")
base = fc[fc.case == "plan"].set_index("batch_date")
noth = fc[fc.case == "nothing"].set_index("batch_date")
WF = sheet("Forecast by night", "P_BUYDESK forecast, every night from February 15 to June 29, 2026", [
    "ESTIMATES. Planning's weekly order lines, split across the week as in the last six weeks; job lengths fitted on the logged nights; then the scheduler rules are replayed.",
    "'Chance late' replays each night 1,000 times with the scatter seen in the logs (job times, volumes within planning's record, file arrival, failed jobs). Late = central forecast after 03:45.",
    "Plan: priority change from Fri Feb 20, month boundaries from Sun Feb 22, A_PRICE_WATERFALL from Wed Mar 4, tempdb from Sun Mar 8. 'Patching moved' starts with April 14."],
    [17, 17, 10, 11, 9, 11, 8, 9, 11, 8, 9, 11, 8, 9, 12, 12, 12, 12])
header(WF, 6, ["Batch date (night)", "Morning read", "Month of morning", "Order lines (forecast)", "Patch night?", "Do nothing: finish", "Late?", "Chance late",
               "Plan: finish", "Late?", "Chance late", "Plan, patching moved: finish", "Late?", "Chance late", "Plan: P_DISPATCH (05:00)", "Plan: P_INVENTORY (05:30)", "Plan: P_SALES (06:00)", "Plan: P_FINANCE (06:30)"], "C7")
for i, d in enumerate(piv.index, 7):
    v = [day(d), f"=A{i}+1", f'=TEXT(B{i},"yyyy-mm")', round(base.order_lines[d]), "yes" if base.patch_night[d] else ""]
    for c in FC:
        col = CL(len(v) + 1)
        v += [stamp(d, piv[c][d]), f"=IF({col}{i}>B{i}+TIME(3,45,0)+0.000001,1,0)", chp[c][d]]
    v += [stamp(d, base[x][d]) for x in ("NP060", "NP050", "NP030", "NP040")]
    put(WF, i, v, [D, D, None, N0, None] + [T, "0", "0%"] * 3 + [T] * 4)
fe = 6 + len(piv)
for a, b in (("F", "G"), ("I", "J"), ("L", "M")):
    WF.conditional_formatting.add(f"{a}7:{b}{fe}", FormulaRule(formula=[f"${b}7=1"], fill=LATEF))
rowf = {d: i for i, d in enumerate(piv.index, 7)}

# ================= Forecast by month =================
WM = sheet("Forecast by month", "The 95% commitment, month by month", [
    "Month = calendar month of the morning. Logged mornings (to February 14) come from 'Finish by night', the rest from 'Forecast by night'.",
    "With 24 or 26 mornings in a month, one miss keeps the commitment (95.8% or 96.2%) and two break it."],
    [24, 12, 12] + [12] * 12)
header(WM, 5, ["Month", "Mornings", "Already logged late"] + [f"{n}: {x}" for n in FC.values() for x in ("late", "on time", "commitment met?", "expected misses*")])
WM.row_dimensions[5].height = 78
cm = R("chance_by_month.csv").set_index(["case", "month"])
for i, (m, nm) in enumerate([("2025-11", "November 2025"), ("2025-12", "December 2025"), ("2026-01", "January 2026"), ("2026-02", "February 2026"),
                             ("2026-03", "March 2026"), ("2026-04", "April 2026"), ("2026-05", "May 2026"), ("2026-06", "June 2026")], 6):
    v = [nm, f"=COUNTIF('Finish by night'!C$7:C${e1},\"{m}\")+COUNTIF('Forecast by night'!C$7:C${fe},\"{m}\")",
         f"=SUMIF('Finish by night'!C$7:C${e1},\"{m}\",'Finish by night'!H$7:H${e1})"]
    for j, c in enumerate(FC):
        late = "GJM"[j]
        o = len(v) + 1
        v += [f"=C{i}+SUMIF('Forecast by night'!C$7:C${fe},\"{m}\",'Forecast by night'!{late}$7:{late}${fe})", f"=1-{CL(o)}{i}/B{i}",
              f'=IF({CL(o + 1)}{i}>=0.95,"yes","no")', (cm.expected_misses[c, m] + (10 if m == "2026-02" else 0)) if m >= "2026-02" else ""]
    put(WM, i, v, [None, "0", "0"] + ["0", "0.0%", None, N1] * 3)
put(WM, 14, ["February to June", "=SUM(B9:B13)", "=SUM(C9:C13)"] + [x for c in "DHL" for x in (f"=SUM({c}9:{c}13)", f"=1-{c}14/B14", "", f"=SUM({CL(openpyxl.utils.column_index_from_string(c) + 3)}9:{CL(openpyxl.utils.column_index_from_string(c) + 3)}13)")],
    [None, "0", "0"] + ["0", "0.0%", None, N1] * 3, bold=True, fill=PALE)
WM["A15"] = "* Average number of misses over the 1,000 noisy replays (February includes the ten already logged). It shows how far chance alone moves the count; the memo quotes the central forecast."
WM["A15"].font = Font(name="Calibri", italic=True, color="44525C")
WM["A16"] = "November starts with the morning of November 3, the first in the log."
WM["A16"].font = Font(name="Calibri", italic=True, color="44525C")
put(WM, 18, ["Late mornings by name"], bold=True)
fm = fc.assign(m=pd.to_datetime(fc.morning))
for i, (c, n) in enumerate(FC.items(), 19):
    z = fm[(fm.case == c) & fm.late].m
    s = ", ".join(z.map(short)) if len(z) < 40 else "every morning from February 16 to June 30 (116 of 116)"
    WM.cell(i, 1, n)
    WM.cell(i, 2, s)
WM.cell(22, 1, "Logged, February")
WM.cell(22, 2, ", ".join((pd.to_datetime(ft.batch_date[(ft.batch_date >= "2026-02-01") & (ft.finish_s > READY_BY["NP020"])]) + pd.Timedelta(days=1)).map(short)))
for i, (m, nm) in enumerate([("9", "February"), ("10", "March"), ("11", "April"), ("12", "May"), ("13", "June")]):
    memo += [(f"{nm}: mornings / late doing nothing", f"='Forecast by month'!B{m}&\" / \"&'Forecast by month'!D{m}", None, "Forecast by month"),
             (f"{nm}: late with the plan", f"='Forecast by month'!H{m}", "0", "Forecast by month"),
             (f"{nm}: late with the plan and patching moved", f"='Forecast by month'!L{m}", "0", "Forecast by month")]
memo += [("November 2025 late / mornings", "='Forecast by month'!C6&\" / \"&'Forecast by month'!B6", None, "Forecast by month"),
         ("December 2025 late / mornings", "='Forecast by month'!C7&\" / \"&'Forecast by month'!B7", None, "Forecast by month")]
put(WM, 24, ["Average finish, forecast", "Do nothing", "Plan", "Plan, patching moved"], bold=True, fill=PALE)
for i, (m, nm) in enumerate([("2026-02", "February (from 16th)"), ("2026-03", "March"), ("2026-04", "April"), ("2026-05", "May"), ("2026-06", "June")], 25):
    put(WM, i, [nm] + [f"=AVERAGEIF('Forecast by night'!C$7:C${fe},\"{m}\",'Forecast by night'!{c}$7:{c}${fe})-AVERAGEIF('Forecast by night'!C$7:C${fe},\"{m}\",'Forecast by night'!B$7:B${fe})" for c in "FIL"], [None, T, T, T])
    for c, n in (("B", "doing nothing"), ("C", "plan")):
        if m != "2026-06":
            memo.append((f"Average finish, {nm}, {n}", f"='Forecast by month'!{c}{i}", "hh:mm", "Forecast by month"))
memo += [("Average finish in June, doing nothing", f"=AVERAGEIF('Forecast by night'!C7:C{fe},\"2026-06\",'Forecast by night'!F7:F{fe})-AVERAGEIF('Forecast by night'!C7:C{fe},\"2026-06\",'Forecast by night'!B7:B{fe})", "hh:mm", "Forecast by night"),
         ("Average finish in June, plan", f"=AVERAGEIF('Forecast by night'!C7:C{fe},\"2026-06\",'Forecast by night'!I7:I{fe})-AVERAGEIF('Forecast by night'!C7:C{fe},\"2026-06\",'Forecast by night'!B7:B{fe})", "hh:mm", "Forecast by night"),
         ("Plan: finish on the morning of February 21", f"='Forecast by night'!I{rowf['2026-02-20']}", "hh:mm", "Forecast by night"),
         ("Plan: chance late, February 21", f"='Forecast by night'!K{rowf['2026-02-20']}", "0%", "Forecast by night"),
         ("Plan: finish on the morning of March 11", f"='Forecast by night'!I{rowf['2026-03-10']}", "hh:mm", "Forecast by night"),
         ("Plan: chance late, March 11", f"='Forecast by night'!K{rowf['2026-03-10']}", "0%", "Forecast by night"),
         ("Plan: latest P_DISPATCH to June 30", f"=SUMPRODUCT(MAX('Forecast by night'!O7:O{fe}-'Forecast by night'!B7:B{fe}))", "hh:mm", "Forecast by night")]

# ================= Plan tests =================
p4 = R("forecast_plus4pct.csv")
PT = sheet("Plan tests", "What each piece of the plan is worth, and what breaks it", [
    "ESTIMATES. Same forecast as before, with one piece taken out of or added to the plan. Mornings from February 16 to June 30, patching not moved.",
    "June column: average finish of the 26 June mornings. 'Against plan' is what that piece is worth in June, in minutes (plus = later than the plan)."],
    [58, 10, 10, 10, 10, 10, 10, 13, 13, 13, 70, 15, 15])
header(PT, 5, ["Case", "Feb (from 16th)", "March", "April", "May", "June", "Total late", "June average finish", "Against plan, min", "June latest finish", "Late mornings", "June, expected misses with chance included", "June, chance of meeting 95%"], "B6")
NM = {"nothing": "Do nothing", "plan": "Plan", "plan plus patch move": "Plan, and patching moved from April", "plan without 0418": "Plan without CR-0418 (month boundaries)",
      "plan without 0421": "Plan without CR-0421 (priorities)", "plan without 0423": "Plan without CR-0423 (A_PRICE_WATERFALL)", "plan without 0415": "Plan without CR-0415 (tempdb)",
      "plan plus flash": "Plan plus CR-0412 all-flash from April 12", "plan plus 0419": "Plan plus CR-0419 snapshot rewrite from April 22",
      "plan plus 0416": "Plan plus CR-0416 eight slots from February 20", "flash only": "CR-0412 all-flash from April 12 and nothing else",
      "undo January": "Undo the January changes only (tempdb, boundaries, fleet jobs)"}
row = 6
prow = {}
for c, n in NM.items():
    z = fm[fm.case == c]
    g = z.groupby("month")
    j = z[z.month == "2026-06"].NP020
    w = ", ".join(z[z.late].m.map(short)) if z.late.sum() < 30 else f"{int(z.late.sum())} mornings"
    put(PT, row, [n] + [int(g.get_group(m).late.sum()) for m in ("2026-02", "2026-03", "2026-04", "2026-05", "2026-06")] + [f"=SUM(B{row}:F{row})", (j.mean() - 5400) / 86400, f"=(H{row}-H$7)*1440", (j.max() - 5400) / 86400, w]
        + ([cm.expected_misses[c, "2026-06"], cm.chance_month_meets_95pct[c, "2026-06"]] if (c, "2026-06") in cm.index else ["", ""]),
        [None] + ["0"] * 6 + ["hh:mm", PM, "hh:mm", None, N1, "0%"])

… (the rest is in the original file)
```

## scripts/05\_chart.py

[Open the file](output/scripts/05_chart.py) · Python code, 2 KB

```
"""The memo's chart: logged finish times, then the forecast with and without the plan."""
import sys
import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as md
import matplotlib.pyplot as plt
from common import *

out = Path(sys.argv[2])
ft, fc = pd.read_csv(out / "finish_times.csv"), pd.read_csv(out / "forecast.csv")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8})
fig, ax = plt.subplots(figsize=(6.9, 2.5), dpi=220)
hr = lambda s: s / 3600 - 1.5
day = lambda b: pd.to_datetime(b) + pd.Timedelta(days=1)
a, b = fc[fc.case == "nothing"], fc[fc.case == "plan"]
ax.plot(day(ft.batch_date), hr(ft.finish_s), ".", color="#5C6B75", ms=4)
ax.plot(day(a.batch_date), hr(a.NP020), ".", color="#B5412B", ms=4)
ax.plot(day(b.batch_date), hr(b.NP020), ".", color="#1F6F8B", ms=4)
ax.plot([pd.Timestamp("2025-10-31"), pd.Timestamp("2026-07-03")], [3.75, 3.75], color="black", lw=0.9)
ax.text(pd.Timestamp("2026-07-05"), 3.75, "03:45\ncommitment", va="center", fontsize=7.5)
ax.text(pd.Timestamp("2025-11-25"), 1.55, "Logged", color="#5C6B75", ha="center")
ax.text(pd.Timestamp("2026-05-02"), 6.55, "Do nothing (forecast)", color="#B5412B", ha="right")
ax.text(pd.Timestamp("2026-04-22"), 1.55, "With the plan (forecast)", color="#1F6F8B", ha="center")
for x, n in (("2026-04-15", "Apr 15"), ("2026-05-13", "May 13"), ("2026-06-10", "Jun 10")):
    y = hr(b[b.batch_date == (pd.Timestamp(x) - pd.Timedelta(days=1)).strftime("%Y-%m-%d")].NP020.iloc[0])
    ax.annotate(n, (pd.Timestamp(x), y), xytext=(0, 5), textcoords="offset points", ha="center", fontsize=7, color="#1F6F8B")
ax.set_ylim(1.2, 8.3)
ax.set_yticks(range(2, 9), [f"0{k}:00" for k in range(2, 9)])
ax.xaxis.set_major_locator(md.MonthLocator())
ax.xaxis.set_major_formatter(lambda x, _: f"{md.num2date(x):%b} {md.num2date(x).day}")
ax.set_xlim(pd.Timestamp("2025-10-31"), pd.Timestamp("2026-07-31"))
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="y", color="#E3E8EB", lw=0.6)
ax.set_axisbelow(True)
fig.tight_layout(pad=0.3)
fig.savefig(out / "chart.png")
```

## scripts/common.py

[Open the file](output/scripts/common.py) · Python code, 8 KB

```
"""Shared pieces: load the logs, replay the scheduler, fit job times, build scenarios.

Needs Python 3.9+, pandas, numpy, openpyxl. No database connection.
"""
import heapq
import json
from pathlib import Path

import numpy as np
import pandas as pd

TZ = "America/Los_Angeles"
READY_BY = {  # publish job -> seconds after 22:30 (runbook section 2)
    "NP020": 5.25 * 3600,  # P_BUYDESK   03:45
    "NP060": 6.50 * 3600,  # P_DISPATCH  05:00
    "NP050": 7.00 * 3600,  # P_INVENTORY 05:30
    "NP030": 7.50 * 3600,  # P_SALES     06:00
    "NP040": 8.00 * 3600,  # P_FINANCE   06:30
}
FLEET = ["NX120", "NM060", "NM070", "NP060"]
# Everything P_BUYDESK waits for, directly or indirectly, is worked out from the job list.
OPEN_MONTH = ["NA010", "NA020"]  # A_ITEM_DAY, A_FILL_RATE: read the open event partition
TRIAL = ("2025-12-15", "2025-12-17")  # six-slot trial, CHG-25-1236
CUTOVER = "2026-01-11"  # first batch night on the new array, CHG-26-0011
FLEET_ON = "2026-01-19"  # CHG-26-0021
GAP_ON = "2026-02-01"  # first night past the last month boundary
EVENTS_PER_LINE, SCANS_PER_LINE = 20, 12  # checked in 01_validate.py


def load(inp):
    inp = Path(inp)
    h = pd.read_csv(inp / "job_run_history.csv")
    for c in ("released_utc", "start_utc", "end_utc"):
        h[c] = pd.to_datetime(h[c]).dt.tz_convert(TZ).dt.tz_localize(None)
    t0 = pd.to_datetime(h.batch_date) + pd.Timedelta(hours=22, minutes=30)
    for a, b in (("rel", "released_utc"), ("st", "start_utc"), ("en", "end_utc")):
        h[a] = (h[b] - t0).dt.total_seconds()
    p = pd.read_csv(inp / "perf_by_job_night.csv")
    ok = h[h.status == "SUCCESS"][["job_id", "batch_date", "rows_processed", "st", "en"]]
    p = p.merge(ok, on=["job_id", "batch_date"], how="left")
    first = h.groupby(["job_id", "batch_date"]).agg(slot_from=("st", "min"), rel=("rel", "min")).reset_index()
    p = p.merge(first, on=["job_id", "batch_date"], how="left")
    p["slot_s"] = p.en - p.slot_from  # seconds the job held a slot, failed attempt included
    lines = p[p.job_id == "NX010"].set_index("batch_date").rows_processed
    p["lines"] = p.batch_date.map(lines)
    return h, p, lines.sort_index()


class Sched:
    """Job list, predecessors, priorities, as exported from the scheduler."""

    def __init__(self, inp):
        s = json.load(open(Path(inp) / "scheduler_jobs.json"))
        self.jobs = [j["job_id"] for j in s["jobs"]]
        self.name = {j["job_id"]: j["name"] for j in s["jobs"]}
        self.prio = {j["job_id"]: j["priority"] for j in s["jobs"]}
        self.pred = {j["job_id"]: list(j["predecessors"]) for j in s["jobs"]}
        self.clock = [j["job_id"] for j in s["jobs"] if j["release"]["type"] == "clock"]
        self.slots = s["worker_slots"]
        up, todo = set(), ["NP020"]
        while todo:
            j = todo.pop()
            if j not in up:
                up.add(j)
                todo += self.pred[j]
        self.buydesk_chain = sorted(up)


def replay(dur, release, prio, pred, slots):
    """Run one night by the runbook rules. Times are seconds after 22:30.

    dur: job -> seconds it holds a slot. release: job -> clock or file time.
    Returns start, end, released, and what each job was waiting on when it started
    ('release', or the job whose end let it start).
    """
    need = {j: [q for q in pred[j] if q in dur] for j in dur}
    left = {j: len(q) for j, q in need.items()}  # predecessors still to finish
    after = {j: [] for j in dur}
    for j, q in need.items():
        for k in q:
            after[k].append(j)
    arrivals = [(release.get(j, 0), j) for j in dur if not left[j]]  # waiting on clock or file only
    heapq.heapify(arrivals)
    ready, running = [], []  # heaps: (priority, released, job) and (end, job)
    st, en, rl, why = {}, {}, {}, {}
    now, freed = arrivals[0][0], None
    while arrivals or running:
        while running and running[0][0] <= now:
            e, j = heapq.heappop(running)
            freed = j
            for k in after[j]:
                left[k] -= 1
                if not left[k]:
                    heapq.heappush(arrivals, (max(e, release.get(k, 0)), k))
        while arrivals and arrivals[0][0] <= now:
            r, j = heapq.heappop(arrivals)
            rl[j] = r
            heapq.heappush(ready, (prio[j], r, j))
        while ready and len(running) < slots:
            _, r, j = heapq.heappop(ready)
            st[j], en[j] = now, now + dur[j]
            if now > r:
                why[j] = ("slot", freed)
            else:
                ps = [q for q in need[j] if en[q] == now]
                why[j] = ("pred", ps[0]) if ps else ("release", None)
            heapq.heappush(running, (en[j], j))
        nxt = ([running[0][0]] if running else []) + ([arrivals[0][0]] if arrivals else [])
        if nxt:
            now = min(nxt)
    return st, en, rl, why


class Model:
    """Expected seconds for every job, fitted on the logged nights (trial nights left out)."""

    def __init__(self, p):
        n = p[~p.batch_date.between(*TRIAL)]
        old, new = n[n.batch_date < CUTOVER], n[n.batch_date >= CUTOVER]
        self.rate = {  # wait seconds per GB
            ("read", "old"): old.data_read_wait_s.sum() / old.data_read_gb.sum(),
            ("read", "new"): new.data_read_wait_s.sum() / new.data_read_gb.sum(),
            ("temp", "old"): old.tempdb_wait_s.sum() / old.tempdb_gb.sum(),
            ("temp", "new"): new.tempdb_wait_s.sum() / new.tempdb_gb.sum(),
        }
        self.cpu, self.read, self.temp, self.other, self.sd = {}, {}, {}, {}, {}
        for j, g in n.groupby("job_id"):
            x = np.log(g.lines / 125000)
            if j in OPEN_MONTH:
                b, a = np.polyfit(g.rows_processed, g.cpu_s, 1)
                fit = a + b * g.rows_processed
                self.cpu[j] = ("lin", a, b)
                self.read[j] = g.data_read_gb.sum() / g.rows_processed.sum()
            else:
                b, a = np.polyfit(x, np.log(g.cpu_s), 1)
                fit = np.exp(a + b * x)
                k = (g.cpu_s / fit).mean()
                self.cpu[j] = ("pow", np.exp(a) * k, b)
                self.read[j] = g.data_read_gb.sum() / g.lines.sum()
            self.temp[j] = g.tempdb_gb.sum() / g.lines.sum()
            self.other[j] = (g.other_wait_s / (g.elapsed_s - g.other_wait_s)).mean()
            self.sd[j] = (g.cpu_s / fit).std()
        # rows reported by the two open-month jobs per order line in the partition
        jan = n[n.batch_date >= "2026-01-01"]
        cum = jan[jan.job_id == "NX010"].set_index("batch_date").rows_processed.sort_index().cumsum()
        self.agg = {}
        for j in OPEN_MONTH:
            g = jan[jan.job_id == j].set_index("batch_date").rows_processed
            self.agg[j] = float((g / cum).iloc[-1])
        fx = p[p.job_id == "NX010"].set_index("batch_date").rel
        self.file_normal = float(fx[fx < 3600].mean())
        self.file_patch = float(fx[fx >= 3600].mean())

    def seconds(self, j, lines, part_lines, read="new", temp="new", read_factor=1.0, cpu_factor=1.0):
        kind, a, b = self.cpu[j]
        if kind == "lin":
            rows = part_lines * self.agg[j]
            cpu, gb = a + b * rows, self.read[j] * rows
        else:
            cpu, gb = a * (lines / 125000) ** b, self.read[j] * lines
        r = gb * self.rate[("read", read)] * read_factor
        t = self.temp[j] * lines * self.rate[("temp", temp)]
        return (cpu * cpu_factor + r + t) * (1 + self.other[j])


def hhmm(sec):
    sec = int(round(sec)) + 22 * 3600 + 30 * 60
    return f"{sec // 3600 % 24:02d}:{sec // 60 % 60:02d}"


def morning(batch_date):
    return pd.Timestamp(batch_date) + pd.Timedelta(days=1)
```

## scripts/README.md

[Open the file](output/scripts/README.md) · text, 3 KB

# P_BUYDESK scripts

Reproduce every figure in the memo and workbook from the 12 supplied files. No database access, nothing is changed anywhere.

    pip install pandas numpy openpyxl matplotlib
    python run_all.py <folder with the input files> <folder for results>

About two minutes, nearly all of it the 1,000 noisy replays in step 3. For a quick run: `python 03_forecast.py <in> <out> 50`.

| Script | What it does |
|---|---|
| common.py | Loads the logs (UTC to local), replays the scheduler by runbook section 3, fits job lengths |
| 01_validate.py | Checks the logs against each other, replays all 90 nights, checks partitions, waits per GB and the six-slot trial |
| 02_causes.py | Splits each late night by cause; replays each change request on the ten late nights |
| 03_forecast.py | Forecasts 116 nights with and without the plan; tests the rebuild against each Sunday window |
| 04_workbook.py | Writes buydesk_figures.xlsx with live formulas |
| 05_chart.py | Draws the memo's chart |

The run should print these. If it does not, the inputs differ.

| Check | Expected |
|---|---|
| Job starts replayed / different from the log | 3,872 / 0 |
| Rows in the last partition less rows loaded since January 1 | -13 and -7 |
| Ten late nights: finish / finish with none of the causes | 04:09 / 03:20 |
| Shares: tempdb, data files, fleet, boundary, order file | +18.6, -18.1, +26.8, +17.2, +4.5 |
| Late mornings February 16 to June 30: do nothing / plan / plan and patching moved | 116 / 8 / 5 |
| Rebuild on February 22 and March 8, minutes (usable) | 238 (330) and 304 (270) |

## How it works, and where to argue with it

- Replay: lowest priority number first, then earliest release, then job ID; a job holds its slot through a retry; nothing is interrupted.
- Cause removed means: tempdb waits at the old seconds per GB; data-file waits at the old seconds per GB; fleet jobs absent; A_ITEM_DAY and A_FILL_RATE cut to February's share of rows; order file at its usual time; no retry time. Everything else on the night stays as logged.
- Shares are Shapley values: the average effect of a cause over every combination of the others. causes.csv also has each cause undone alone and the calendar-order split.
- Forecast job time = processor seconds (fitted to order lines, or to rows read for the two open-month jobs) + GB x seconds per GB + a fixed share for the rest.
- Plan dates are constants at the top of 03_forecast.py. Change one and rerun.
- The random seed is fixed, so the chances repeat. They depend on the numpy version only in the last digit or so.

## scripts/run\_all.py

[Open the file](output/scripts/run_all.py) · Python code, 1 KB

```
"""python run_all.py <folder with the 12 input files> <folder for results>"""
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
inp, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
out.mkdir(parents=True, exist_ok=True)
for s, extra in (("01_validate.py", []), ("02_causes.py", []), ("03_forecast.py", []), ("04_workbook.py", [out / "buydesk_figures.xlsx"]), ("05_chart.py", [])):
    print(f"\n===== {s}", flush=True)
    subprocess.run([sys.executable, here / s, inp, out, *extra], check=True)
```
