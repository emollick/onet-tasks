# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## alert\_rules\_Q2\_2026.json

[Open the file](output/alert_rules_Q2_2026.json) · JSON data, 4 KB

```
{
  "file": "alert_rules.json",
  "version": "2026-Q2",
  "owner": "Trading Systems Metrics",
  "evaluation_interval_s": 60,
  "suppress_repeat_min": 15,
  "fields": {
    "measure": "expression in plain words over the log fields",
    "scope": "platform | gateway | instrument",
    "window_min": "look-back in minutes, or null for an event rule",
    "statistic": "how the window is reduced to one number",
    "operator": "> or <",
    "threshold": "a number, or a map keyed by scope and time band",
    "min_orders": "fewest orders in the window before the rule is evaluated",
    "for_windows": "consecutive evaluations that must breach",
    "session_ct": "hours the rule is live, Chicago time",
    "action": "page | ticket"
  },
  "rules": [
    {
      "id": "PG-01",
      "name": "Host heartbeat lost",
      "measure": "seconds since last heartbeat, any host",
      "scope": "platform",
      "window_min": null,
      "statistic": "max",
      "operator": ">",
      "threshold": 90,
      "min_orders": null,
      "for_windows": 1,
      "session_ct": "08:30-15:00",
      "action": "page"
    },
    {
      "id": "PG-02",
      "name": "Slow venue acknowledgement",
      "measure": "milliseconds from gw_out_ts_utc to the venue's acceptance (first exec report with exec_type_150 = 0; 150 = A and 150 = 8 are not acceptances), orders accepted in the window",
      "scope": "gateway",
      "window_min": 5,
      "statistic": "p50",
      "operator": ">",
      "threshold": {
        "GW-A": {
          "08:30-09:05": 240,
          "09:05-14:30": 120,
          "14:30-15:00": 240
        },
        "GW-B": {
          "08:30-09:05": 200,
          "09:05-14:30": 120,
          "14:30-15:00": 200
        }
      },
      "min_orders": 4,
      "for_windows": 1,
      "session_ct": "08:30-15:00",
      "action": "page"
    },
    {
      "id": "PG-03",
      "name": "Refusals in one instrument",
      "measure": "number of exec reports with exec_type_150 = 8, repeats of the same slice included",
      "scope": "instrument",
      "window_min": 10,
      "statistic": "count",
      "operator": ">",
      "threshold": 1,
      "min_orders": 1,
      "for_windows": 1,
      "session_ct": "08:30-15:00",
      "action": "page"
    },
    {
      "id": "PG-04",
      "name": "Orders due not accepted by venue",
      "measure": "for each instrument, orders in the parent schedule that have fallen due since the venue last accepted one (150 = 0) and are more than 2 seconds overdue, orders refused (150 = 8) left out; worst instrument; page text to name every instrument above threshold",
      "scope": "platform",
      "window_min": null,
      "statistic": "max",
      "operator": ">",
      "threshold": 1,
      "min_orders": null,
      "for_windows": 1,
      "session_ct": "08:30-15:00",
      "action": "page"
    },
    {
      "id": "TK-01",
      "name": "Host clock out of line",
      "measure": "size of offset_us in the clock audit, sign ignored, any host, one ticket per host per day",
      "scope": "platform",
      "window_min": null,
      "statistic": "max",
      "operator": ">",
      "threshold": 1000,
      "min_orders": null,
      "for_windows": 1,
      "session_ct": "07:00-18:00",
      "action": "ticket"
    },
    {
      "id": "TK-02",
      "name": "Day slow against M2 target",
      "measure": "venue acknowledgement as in PG-02, whole session, evaluated once after the close",
      "scope": "gateway",
      "window_min": 390,
      "statistic": "p99",
      "operator": ">",
      "threshold": 200,
      "min_orders": 100,
      "for_windows": 1,
      "session_ct": "15:00-15:05",
      "action": "ticket"
    },
    {
      "id": "TK-03",
      "name": "Single orders missed",
      "measure": "orders due in the day that the venue did not accept within 2 seconds, refusals and orders inside a paged event left out, evaluated once after the close",
      "scope": "platform",
      "window_min": 390,
      "statistic": "count",
      "operator": ">",
      "threshold": 0,
      "min_orders": null,
      "for_windows": 1,
      "session_ct": "15:00-15:05",
      "action": "ticket"
    }
  ]
}
```

## Q1\_2026\_committee\_memo.docx

[Open the file](output/Q1_2026_committee_memo.docx) · Word document, 41 KB

**To:** Clyde Chapman and the Trading Systems Oversight Committee, for 23 April 2026  
**From:** Eric Knight, Hedging Systems and Analytics **Through:** Frances Gonzalez, Director  
**Date:** 17 April 2026 (draft for Frances Gonzalez's review)

**We recommend that you do not retire GW-A on 30 April.** Extend its support by three months and decide in July, after a fair test. Re-worked from the logs, the case for relying on GW-B alone does not hold: GW-B is slower than GW-A was at the open and close, and it had an outage in February that nobody recorded.

#### What we need you to decide

1.  **Decline the 7 April proposal.** GW-A stays in service, and ES, NQ and MFS do not move to GW-B on 27 April.

2.  **Approve the three-month extension of GW-A support,** May to July, at \$21,900 a month: **\$65,700**. Larrabee Systems needs our answer in writing by **Friday 24 April, the day after you meet**. Renewing for twelve months would cost \$223,200 and commit us past the test.

3.  **Agree one exception to your paging standard for Q2:** the alert for slow orders may take about 15 minutes, not 10. The reason is under "Alerts" below.

#### How the platform ran

The program sends about 820 orders a day in seven futures contracts. Our hedge engine releases each order, and a gateway passes it through our broker (the FCM) to the exchange. GW-A is our own gateway. GW-B is run by the FCM. It has carried the Treasury contracts since 17 February, and about half of the RTY orders since 9 March.

| **Measure**                                                             | **Target**     | **Jan** | **Feb** | **Mar**     | **Quarter** | **Dashboard said for March** |
|-------------------------------------------------------------------------|----------------|---------|---------|-------------|-------------|------------------------------|
| Availability: share of the session each contract could be traded        | 99.50% or more | 99.80   | 99.77   | **99.47**   | 99.67       | 100.00, pass                 |
| Acknowledgement: time for the exchange to accept, slowest 1 in 100 (ms) | 200 or less    | 181     | 194     | **211**     | 198         | 166, pass                    |
| Timeliness: orders accepted within 2 seconds of falling due             | 99.50% or more | 99.71   | 99.60   | **99.37**   | 99.56       | 99.97, pass                  |
| Internal latency: time inside our own systems, slowest 1 in 100 (ms)    | 15 or less     | 12.7    | 12.8    | 13.8 (est.) | 13.2 (est.) | 12.2, pass                   |
| Refusals: orders turned away by the FCM or exchange                     | 0.50% or less  | 0.04    | 0.06    | 0.10        | 0.07        | 1.65, fail                   |
| Completion: contracts filled, of those scheduled                        | 98.50% or more | 99.14   | 98.73   | 98.87       | 98.92       | 98.38, fail                  |

The quarter met all six targets, two of them narrowly. **March missed three** (shaded; ms is thousandths of a second). The dashboard had five of the six March results wrong. It stopped the clock on GW-B orders when the FCM received them, not when the exchange accepted them. It looked for outages only by asking whether our computers were running. It also counted repeat attempts as new orders. The workbook reconciles every figure.

| **Date** | **What happened (Chicago time)**                                                               | **Minutes** | **Orders hit** | **Contracts unfilled** | **In the incident log?** |
|----------|------------------------------------------------------------------------------------------------|-------------|----------------|------------------------|--------------------------|
| 14 Jan   | GW-A crashed at 10:07. All seven contracts stopped.                                            | 17          | 36             | 0                      | Yes                      |
| 5 Feb    | GW-A lost its link to the ICE exchange at 12:45. MFS stopped.                                  | 40          | 13             | 20                     | Yes                      |
| 24 Feb   | GW-B took Treasury orders from 13:09 but the exchange accepted none.                           | 29          | 24             | 241                    | **No**                   |
| 11 Mar   | The hedge engine released no orders from 11:12. All seven contracts stopped.                   | 47          | 86             | 273                    | **No**                   |
| 19 Mar   | ES buys refused from 10:33: the FCM had not reset our position limit after the quarterly roll. | 35          | 11             | 27                     | Yes                      |
| 26 Mar   | GW-B slow for Treasuries from 14:31 to the close. All orders filled.                           | 29          | 41             | 0                      | Yes, cause open          |

The engine works unfilled contracts into later orders. The two unrecorded outages sent no page and were not on the dashboard. The 11 March stop by itself took March below the availability target.

#### Why GW-A should stay for now

**GW-B is slower at the open and close.** In Q1, 98% of the orders that took over 200 ms fell in the first or last half hour of the day. At those times, Treasury orders became slower after they moved to GW-B:

| **Treasury orders, time for the exchange to accept (ms)** | **Typical, GW-A** | **Typical, GW-B** | **Slowest 1 in 100, GW-A** | **Slowest 1 in 100, GW-B** |
|-----------------------------------------------------------|-------------------|-------------------|----------------------------|----------------------------|
| First and last half hours                                 | 62                | **85**            | 140                        | **362**                    |
| Rest of the day                                           | 55                | 47                | 93                         | 74                         |

Equity index orders, which stayed on GW-A, did not slow over the same weeks (322 before, 320 after). Nor does the 26 March event explain it: without that day GW-B's 362 is still 333. This compares the weeks before the move with the weeks after, so it shows that GW-B is slower, not why. That needs the side-by-side trial below.

- **The published speed advantage was a measuring fault.** The paper puts the slowest 1 in 100 at 46 ms on GW-B and 210 on GW-A. Timed to the exchange, GW-B is 214. Both are over 200.

- **The RTY trial could not show the problem.** It gave GW-B the even-numbered half hours. The first and the last are both odd, so GW-B never carried an open or a close. ES, NQ and MFS have never used GW-B at all.

- **GW-B has also failed.** On 24 February the contracts still on GW-A kept trading. With GW-A gone, a fault like that could stop all seven, with nothing to fall back on. Neither that outage nor the 26 March slowdown has been explained.

- **The step cannot be undone quickly.** Once GW-A is shut down, getting new exchange sessions certified takes about ten weeks.

The paper is right on two points. GW-B is faster through the middle of the day (RTY typically 48 ms against 55), and GW-A failed twice in Q1. Moving to GW-B may yet be the right answer. But most of GW-A's 299 refusals were repeats from 19 March, caused by the FCM's own limit. The same limit applies to orders sent through GW-B.

#### What should happen next

| **Action**                                                                                                                                                                                                  | **Owner (proposed)**   | **By**                       |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|------------------------------|
| Give Larrabee our written answer. Ask what it would offer after 31 July, in case the test fails.                                                                                                            | Ryan Hall              | 24 April                     |
| Open incidents for 24 February and 11 March. Get the cause of 24 February and 26 March from the FCM in writing.                                                                                             | Ryan Hall; B. Mills    | 1 May                        |
| Run a fair trial: RTY and Treasuries change gateway on alternate days, so each carries opens and closes. Add ES, NQ and MFS one at a time once the FCM has explained both events.                           | Ryan Hall              | From 27 April                |
| Have the FCM confirm our position limit before the June roll, and rehearse switching a contract between gateways.                                                                                           | K. Kowalski; Ryan Hall | Early June                   |
| Bring the result to the Committee with the Q2 pack. Retire GW-A only if GW-B is no slower in the same contracts and half hours, both causes are fixed, every contract has been tried, and the switch works. | Frances Gonzalez       | July meeting, before 31 July |

#### Alerts

In Q1 the on-call analysts were paged 267 times. Four of those pages were about a real event, and four of the six events sent none. Run against Q1, the new rules send 14 pages, all for real events, and catch five of the six within your 10-minute limit. The sixth, 26 March, takes 15 minutes because for its first ten minutes the orders looked like any other close. Of 114 rules tried, the best that was quick enough would have sent 33 false pages at the close alone. Your limit is about 12 a quarter for all rules together. The 15 minutes assumes the rules are checked every minute, as their settings say. Past pages suggest every five minutes, which would make it 19. That must be fixed before the rules go live. The new rules were set using Q1, so expect a few false pages in Q2.

#### What the logs do not settle

The causes of 24 February, 11 March and 26 March; why GW-B slows at the open and close; and how ES, NQ and MFS would fare on it. Fifteen orders (105 contracts) have no recorded outcome, and the FCM should confirm what became of them. March internal latency is an estimate, because GW-B's clock ran about 3 ms slow from 2 March. It passes either way.

## Q1\_2026\_metrics\_pack.xlsx

[Open the file](output/Q1_2026_metrics_pack.xlsx) · Excel workbook, 8.4 MB

**Sheet: Read\_me**

| Hedge trading platform: Q1 2026 metrics pack (TSM-04 rev. 6) |   |
|---|---|
| Session days 2 January to 31 March 2026 (61). Worked from the order, execution report, parent schedule, heartbeat and clock logs. Prepared for Frances Gonzalez; for re-performance by Internal Audit. Draft of 17 April 2026. |   |
| Result |   |
| Quarter | All six metrics meet target for Q1 as a whole. M2, the slowest 1% of acknowledgements, passes with 2 ms to spare. |
| March | March misses three: M1 availability, M2 acknowledgement p99 and M3 timeliness. The dashboard showed those three passing and showed M5 and M6 failing. It was wrong on all five. |
| Outages | Four outages, one block and one slowdown. Two of the outages (24 February on GW-B, 11 March at the hedge engine) are not in the incident log, did not page and did not show on the dashboard. |
| Reconciliation | All 24 monthly figures reconcile. Largest of the left-over checks: |
|   | 0 |
| Paging | Q2 rules, run over Q1: 14 pages, all in events, against 267 (263 false). Five of six events page within 10 minutes. The sixth takes 15; none of 114 rules tried could page it inside 10 and stay within the page limit. |
| Sheets |   |
| Scorecard | Six metrics by month and quarter with pass or fail; what the dashboard said; how the standard was read. |
| Reconciliation | Dashboard to this pack, 24 monthly figures, each item sized. |
| Daily | Six metrics for each of 61 days with pass or fail. |
| Events | Every in-session outage, block and slowdown: start, end, instruments, orders. |
| Outage\_detail | The 18 instrument outages behind M1. |
| Single\_orders | 52 orders missed one at a time. |
| Gateways | The evidence in the GW-A paper, re-worked. |
| Clock | GW-B clock fault from 2 March and the correction to M4. |
| Rules\_Q2 | The Q2 paging rules in words, with reasons and limits. |
| Backtest | What each rule catches, how soon, at what cost in pages. |
| Backtest\_pages, Backtest\_evidence | Each page; headroom; 26 March by the minute. |
| Reperform | Type an order ID and see its figures worked from the time stamps. |
| Not\_settled | Questions the logs do not answer. |
| Data\_orders\_due, Data\_messages | All 49,921 orders due and all 50,171 order messages. Everything above is worked from these. |
| Conventions |   |
| Time | Logs are in UTC. The incident log is in Pacific time. Chicago is UTC-6 until 6 March and UTC-5 from 9 March (clocks changed on 8 March). |
| Formulas and values | Scorecard, Reconciliation, Daily, Outage\_detail minutes and Reperform are live formulas. The two data sheets, Gateways, Clock and the back-test hold values computed from the logs. |

**Sheet: Scorecard**

| Scorecard: the six TSM-04 metrics, by month and for the quarter |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Every figure is a live formula on Data\_orders\_due, Data\_messages or Outage\_detail. The quarter is worked from the quarter's orders, not from the months. Percentiles are interpolated linearly. |   |   |   |   |   |   |   |   |   |   |
| M4 includes an estimated clock correction for GW-B from 2 March (sheet Clock). As logged, March M4 is p50 4.00 and p99 12.37 ms. It passes either way. |   |   |   |   |   |   |   |   |   |   |
| Ref | Metric | Target | Jan 2026 | Feb 2026 | Mar 2026 | Q1 2026 | Jan | Feb | Mar | Q1 |
| M1 | Availability, % | 99.50 or more | 99.7955 | 99.7662 | 99.4658 | 99.6675 | Pass | Pass | FAIL | Pass |
| M2 | Order acknowledgement p50, ms |   | 58.15 | 57.486 | 55.649 | 57.234 | no target | no target | no target | no target |
| M2 | Order acknowledgement p99, ms | 200 or less | 181.4 | 193.532 | 211.071 | 197.758 | Pass | Pass | FAIL | Pass |
| M3 | Timeliness, % | 99.50 or more | 99.7122 | 99.6013 | 99.3736 | 99.5553 | Pass | Pass | FAIL | Pass |
| M4 | Internal latency p50, ms |   | 4.575 | 4.707 | 4.884 | 4.731 | no target | no target | no target | no target |
| M4 | Internal latency p99, ms | 15 or less | 12.691 | 12.8065 | 13.823 | 13.1593 | Pass | Pass | Pass | Pass |
| M5 | Refusals, % | 0.50 or less | 0.0367 | 0.0643 | 0.0998 | 0.0681 | Pass | Pass | Pass | Pass |
| M6 | Schedule completion, % | 98.50 or more | 99.1426 | 98.7304 | 98.8691 | 98.9163 | Pass | Pass | Pass | Pass |
| What the dashboard published (export of 6 April) |   |   |   |   |   |   |   |   |   |   |
| Ref | Metric | Target | Jan 2026 | Feb 2026 | Mar 2026 | Q1 2026 | Jan | Feb | Mar | Q1 |
| M1 | Availability, % | 99.50 or more | 99.78 | 100 | 100 | not published | Pass | Pass | Pass | n/a |
| M2 | Order acknowledgement p50, ms |   | 58.3 | 55.3 | 49.1 | not published | no target | no target | no target | n/a |
| M2 | Order acknowledgement p99, ms | 200 or less | 177.9 | 174.2 | 166.3 | not published | Pass | Pass | Pass | n/a |
| M3 | Timeliness, % | 99.50 or more | 99.97 | 99.94 | 99.97 | not published | Pass | Pass | Pass | n/a |
| M4 | Internal latency p50, ms |   | 4.58 | 4.71 | 3.99 | not published | no target | no target | no target | n/a |
| M4 | Internal latency p99, ms | 15 or less | 12.66 | 12.69 | 12.21 | not published | Pass | Pass | Pass | n/a |
| M5 | Refusals, % | 0.50 or less | 0.04 | 0.06 | 1.65 | not published | Pass | Pass | FAIL | n/a |
| M6 | Schedule completion, % | 98.50 or more | 99.14 | 98.75 | 98.38 | not published | Pass | Pass | FAIL | n/a |
| Counts behind the figures |   |   |   |   |   |   |   |   |   |   |
|   | Count |   | Jan 2026 | Feb 2026 | Mar 2026 | Q1 2026 |   |   |   |   |
|   | Orders due (slices in the parent schedule) |   | 16330 | 15551 | 18040 | 49921 |   |   |   |   |
|   | Order messages sent |   | 16330 | 15546 | 18295 | 50171 |   |   |   |   |
|   | Orders due accepted by the venue within 2 s |   | 16283 | 15489 | 17927 | 49699 |   |   |   |   |
|   | Orders due refused at least once |   | 6 | 10 | 18 | 34 |   |   |   |   |
|   | Refusal reports received (repeats counted) |   | 6 | 10 | 301 | 317 |   |   |   |   |
|   | Orders due never sent |   | 0 | 5 | 30 | 35 |   |   |   |   |
|   | Contracts scheduled |   | 129227 | 120742 | 143867 | 393836 |   |   |   |   |
|   | Contracts filled |   | 128119 | 119209 | 142240 | 389568 |   |   |   |   |
|   | Scheduled instrument-minutes |   | 54600 | 51870 | 60060 | 166530 |   |   |   |   |
|   | Unavailable instrument-minutes |   | 111.639 | 121.267 | 320.862 | 553.768 |   |   |   |   |
|   | How the standard was read where it leaves room: |   |   |   |   |   |   |   |   |   |
|   | M1: an outage is two or more orders due in a row in one instrument, neither accepted within 2 s nor refused, from the due time of the first to the venue's next acceptance. The minutes base is 7 instruments x 390 minutes x days, whether or not a cycle had a parent order. |   |   |   |   |   |   |   |   |   |
|   | M2 and M3: "accepted by the venue" means an execution report with 150 = 0 (New). 150 = A (Pending New) is the FCM saying it has the order, not the venue accepting it. |   |   |   |   |   |   |   |   |   |
|   | M3: a refused order was not accepted, so it misses M3 as well as counting under M5. M3 and M5 count each order due once, however many times it was sent. |   |   |   |   |   |   |   |   |   |
|   | M4: all order messages sent, repeats included. M6: contracts filled under a slice, whichever message filled them. |   |   |   |   |   |   |   |   |   |

**Sheet: Reconciliation**

| Reconciliation: dashboard to this pack, every monthly figure |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Start at the published figure, add each reconciling item, arrive at the figure in this pack. Items are applied in the order shown; a different order would move a little between items, not the total. Units are those of the metric. "Left over" is a check and must be zero. |   |   |   |   |   |   |   |
| The job (metrics\_job.sql) was replayed on the logs and matches the dashboard export for all 24 monthly figures and all 61 days, so every difference below is a difference of method. |   |   |   |   |   |   |   |
| M1  Availability, %   (target: 99.50 or more) |   |   |   |   |   |   |   |
|   | Jan 2026 | Feb 2026 | Mar 2026 | Reason and source |   |   |   |
| Published by the dashboard | 99.78 | 100 | 100 | Dashboard export, 6 April 2026 |   |   |   |
| Rounding in the published figure | 0.004 | 0 | 0 | Replayed job figure less the figure as published. (14 January: heartbeat gap of 1,011 s.) |   |   |   |
| Heartbeat gap of 14 January taken out | 0.216 | 0 | 0 | The job counts an outage only when a host stops sending heartbeats, and then for every instrument alike. TSM-04 measures orders the venue did not accept. |   |   |   |
| E1  14 January, GW-A crash, all seven | -0.2045 | 0 | 0 | Outage\_detail. Same event, measured from the orders. |   |   |   |
| E2  5 February, ICE session lost, MFS | 0 | -0.0776 | 0 | Heartbeats were normal, so the dashboard did not see it. |   |   |   |
| E3  24 February, GW-B Treasuries | 0 | -0.1562 | 0 | Heartbeats were normal. Not in the incident log. |   |   |   |
| E4  11 March, orders stopped at source, all seven | 0 | 0 | -0.5342 | Heartbeats were normal. Not in the incident log. |   |   |   |
| Reported in this pack | 99.7955 | 99.7662 | 99.4658 | Scorecard |   |   |   |
| Left over (check) | 0 | 0 | 0 |   |   |   |   |
| Result: published / this pack | Pass / Pass | Pass / Pass | Pass / FAIL |   |   |   |   |
| M2  Order acknowledgement p50, ms   (no target) |   |   |   |   |   |   |   |
|   | Jan 2026 | Feb 2026 | Mar 2026 | Reason and source |   |   |   |
| Published by the dashboard | 58.3 | 55.3 | 49.1 | Dashboard export, 6 April 2026 | working: running figure |   |   |
| Rounding in the published figure | -0.006 | -0.0031 | 0.04 | Replayed job figure less the figure as published. | 58.294 | 55.2969 | 49.14 |
| Average of daily percentiles replaced by percentile of all orders in the month | -0.153 | 0.4141 | 0.793 | TSM-04 s.3: the percentile is of all orders in the period. The job averages 20 or so daily values. | 58.141 | 55.711 | 49.933 |
| Refused orders taken out | 0.009 | 0.004 | 0.347 | The job times the first report back, whatever it is. A refusal is not an acceptance. In March 301 refusals came back quickly. | 58.15 | 55.715 | 50.28 |
| GW-B timed to the venue's acceptance, not the FCM's receipt | 0 | 1.771 | 5.369 | GW-B sends 150=A (pending) about 42 ms after the order leaves, before the venue answers with 150=0. GW-A does not pass 150=A. The job takes the first. GW-B release note 2026.1-07. | 58.15 | 57.486 | 55.649 |
| Reported in this pack | 58.15 | 57.486 | 55.649 | Scorecard |   |   |   |
| Left over (check) | 0 | 0 | 0 |   |   |   |   |
| M2  Order acknowledgement p99, ms   (target: 200 or less) |   |   |   |   |   |   |   |
|   | Jan 2026 | Feb 2026 | Mar 2026 | Reason and source |   |   |   |
| Published by the dashboard | 177.9 | 174.2 | 166.3 | Dashboard export, 6 April 2026 | working: running figure |   |   |
| Rounding in the published figure | -0.045 | -0.0497 | -0.0039 | Replayed job figure less the figure as published. | 177.855 | 174.15 | 166.296 |
| Average of daily percentiles replaced by percentile of all orders in the month | 3.5313 | 3.3129 | 4.1607 | TSM-04 s.3: the percentile is of all orders in the period. The job averages 20 or so daily values. | 181.386 | 177.463 | 170.457 |
| Refused orders taken out | 0.0133 | 0.0166 | 0.3494 | As above. | 181.4 | 177.48 | 170.806 |
| GW-B timed to the venue's acceptance, not the FCM's receipt | 0 | 16.0522 | 40.2644 | GW-B sends 150=A (pending) about 42 ms after the order leaves, before the venue answers with 150=0. GW-A does not pass 150=A. The job takes the first. GW-B release note 2026.1-07. | 181.4 | 193.532 | 211.071 |
| Reported in this pack | 181.4 | 193.532 | 211.071 | Scorecard |   |   |   |
| Left over (check) | 0 | 0 | 0 |   |   |   |   |
| Result: published / this pack | Pass / Pass | Pass / Pass | Pass / FAIL |   |   |   |   |
| M3  Timeliness, %   (target: 99.50 or more) |   |   |   |   |   |   |   |
|   | Jan 2026 | Feb 2026 | Mar 2026 | Reason and source |   |   |   |
| Published by the dashboard | 99.97 | 99.94 | 99.97 | Dashboard export, 6 April 2026 | working: running figure |   |   |
| Rounding in the published figure | -0.0006 | 0.0021 | -0.0028 | Replayed job figure less the figure as published. | 99.9694 | 99.9421 | 99.9672 |
| Refused orders no longer counted as on time | -0.0367 | -0.0643 | -1.6453 | The job counts a fast refusal as a timely order. | 99.9326 | 99.8778 | 98.3219 |
| Each order due counted once; orders never sent brought in | 0 | -0.0321 | 1.3898 | Base moves from messages sent to orders due. February: 5 never sent. March: 285 repeats out, 30 never sent in. | 99.9326 | 99.8457 | 99.7118 |
| GW-B timed to the venue's acceptance, not the FCM's receipt | 0 | -0.1929 | -0.0166 | This brings in the 24 Treasury orders of 24 February and 3 others that the FCM took but the venue never accepted, and slow acceptances. | 99.9326 | 99.6528 | 99.6951 |
| Clock starts when the order falls due, not when it leaves the gateway | -0.2205 | -0.0514 | -0.3215 | Brings in orders held back in the engine or behind a dead gateway (14 January, 5 February, 11 March, 19 March) and sent late. | 99.7122 | 99.6013 | 99.3736 |
| Reported in this pack | 99.7122 | 99.6013 | 99.3736 | Scorecard |   |   |   |
| Left over (check) | 0 | 0 | 0 |   |   |   |   |
| Result: published / this pack | Pass / Pass | Pass / Pass | Pass / FAIL |   |   |   |   |
| M4  Internal latency p50, ms   (no target) |   |   |   |   |   |   |   |
|   | Jan 2026 | Feb 2026 | Mar 2026 | Reason and source |   |   |   |
| Published by the dashboard | 4.58 | 4.71 | 3.99 | Dashboard export, 6 April 2026 | working: running figure |   |   |
| Rounding in the published figure | -0.0033 | -0.0029 | 0.0014 | Replayed job figure less the figure as published. | 4.5767 | 4.7071 | 3.9914 |
| Average of daily percentiles replaced by percentile of all orders in the month | -0.0017 | -0.0001 | 0.0096 | As for M2. | 4.575 | 4.707 | 4.001 |
| GW-B clock corrected, 2 to 31 March (estimate) | 0 | 0 | 0.883 | From CHG-0131 on 2 March the GW-B clock ran about 3 ms behind the reference, so GW-B's internal times came out about 3 ms too short. Corrected with the hourly clock audit. See Clock. | 4.575 | 4.707 | 4.884 |
| Reported in this pack | 4.575 | 4.707 | 4.884 | Scorecard |   |   |   |
| Left over (check) | 0 | 0 | 0 |   |   |   |   |
| M4  Internal latency p99, ms   (target: 15 or less) |   |   |   |   |   |   |   |
|   | Jan 2026 | Feb 2026 | Mar 2026 | Reason and source |   |   |   |
| Published by the dashboard | 12.66 | 12.69 | 12.21 | Dashboard export, 6 April 2026 | working: running figure |   |   |
| Rounding in the published figure | 0.0014 | -0.0045 | -0.0036 | Replayed job figure less the figure as published. | 12.6614 | 12.6855 | 12.2064 |
| Average of daily percentiles replaced by percentile of all orders in the month | 0.0296 | 0.121 | 0.1678 | As for M2. | 12.691 | 12.8065 | 12.3742 |
| GW-B clock corrected, 2 to 31 March (estimate) | 0 | 0 | 1.4488 | From CHG-0131 on 2 March the GW-B clock ran about 3 ms behind the reference, so GW-B's internal times came out about 3 ms too short. Corrected with the hourly clock audit. See Clock. | 12.691 | 12.8065 | 13.823 |
| Reported in this pack | 12.691 | 12.8065 | 13.823 | Scorecard |   |   |   |

… (27 more rows in the original file)

**Sheet: Daily**

| The six metrics by day, with pass or fail against target |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Live formulas on the data sheets. A day holds about 820 orders, so its p99 rests on about eight of them and moves around more than the month does. Columns U to X are the dashboard's own daily figures, replayed; they feed the Reconciliation. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Orders due | M1 avail. % | M2 p50 ms | M2 p99 ms | M3 timely % | M4 p50 ms | M4 p99 ms | M5 refused % | M6 complete % | M1 | M2 | M3 | M4 | M5 | M6 |
| 2026-01-02 | 809 | 100 | 58.904 | 200.191 | 100 | 4.569 | 12.1308 | 0 | 99.3391 | Pass | FAIL | Pass | Pass | Pass | Pass |
| 2026-01-05 | 772 | 100 | 58.923 | 172.609 | 99.8705 | 4.5905 | 12.1863 | 0.1295 | 99.3635 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-01-06 | 797 | 100 | 56.674 | 142.346 | 99.8745 | 4.573 | 12.9862 | 0.1255 | 98.8732 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-01-07 | 867 | 100 | 58.514 | 188.891 | 100 | 4.561 | 13.0936 | 0 | 99.5426 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-01-08 | 804 | 100 | 57.678 | 235.916 | 100 | 4.6105 | 11.6551 | 0 | 99.3628 | Pass | FAIL | Pass | Pass | Pass | Pass |
| 2026-01-09 | 801 | 100 | 57.239 | 166.45 | 100 | 4.628 | 11.464 | 0 | 99.2361 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-01-12 | 794 | 100 | 57.499 | 150.311 | 100 | 4.62 | 11.4693 | 0 | 98.842 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-01-13 | 793 | 100 | 58.767 | 179.411 | 99.8739 | 4.619 | 12.7105 | 0.1261 | 99.1959 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-01-14 | 834 | 95.9107 | 58.0825 | 175.852 | 95.6835 | 4.5215 | 13.6894 | 0 | 99.3685 | FAIL | Pass | FAIL | Pass | Pass | Pass |
| 2026-01-15 | 770 | 100 | 57.1915 | 157.515 | 100 | 4.587 | 15.7112 | 0 | 98.9965 | Pass | Pass | Pass | FAIL | Pass | Pass |
| 2026-01-16 | 840 | 100 | 59.522 | 182.308 | 100 | 4.537 | 12.4573 | 0 | 99.4687 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-01-20 | 841 | 100 | 58.577 | 198.96 | 99.6433 | 4.557 | 15.0186 | 0 | 98.7442 | Pass | Pass | Pass | FAIL | Pass | Pass |
| 2026-01-21 | 848 | 100 | 61.398 | 220.294 | 99.7642 | 4.5975 | 11.8378 | 0.2358 | 99.1705 | Pass | FAIL | Pass | Pass | Pass | Pass |
| 2026-01-22 | 842 | 100 | 57.935 | 146.802 | 100 | 4.645 | 11.4122 | 0 | 99.1327 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-01-23 | 791 | 100 | 58.251 | 185.298 | 100 | 4.506 | 12.1176 | 0 | 99.5409 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-01-26 | 800 | 100 | 58.188 | 182.587 | 99.75 | 4.59 | 12.9127 | 0 | 99.3059 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-01-27 | 871 | 100 | 58.649 | 180.986 | 100 | 4.577 | 12.224 | 0 | 99.4507 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-01-28 | 825 | 100 | 56.627 | 152.259 | 99.8788 | 4.524 | 11.4733 | 0.1212 | 98.0164 | Pass | Pass | Pass | Pass | Pass | FAIL |
| 2026-01-29 | 831 | 100 | 59.223 | 184.908 | 100 | 4.534 | 12.7239 | 0 | 98.8224 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-01-30 | 800 | 100 | 58.163 | 153.583 | 100 | 4.5875 | 13.9544 | 0 | 99.0402 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-02-02 | 795 | 100 | 60.564 | 201.15 | 99.8742 | 4.592 | 12.3471 | 0 | 99.1144 | Pass | FAIL | Pass | Pass | Pass | Pass |
| 2026-02-03 | 855 | 100 | 58.427 | 164.503 | 99.883 | 4.602 | 12.9158 | 0 | 99.0601 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-02-04 | 837 | 100 | 56.7035 | 151.558 | 99.8805 | 4.562 | 12.9596 | 0.1195 | 99.4749 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-02-05 | 847 | 98.5251 | 56.882 | 165.004 | 98.229 | 4.53 | 11.8069 | 0.1181 | 99.2405 | FAIL | Pass | FAIL | Pass | Pass | Pass |
| 2026-02-06 | 806 | 100 | 59.6435 | 161.312 | 100 | 4.581 | 11.7607 | 0 | 99.0831 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-02-09 | 807 | 100 | 58.9565 | 174.215 | 99.8761 | 4.626 | 10.916 | 0 | 98.2239 | Pass | Pass | Pass | Pass | Pass | FAIL |
| 2026-02-10 | 819 | 100 | 57.93 | 174.818 | 99.7558 | 4.594 | 13.6585 | 0.2442 | 98.6251 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-02-11 | 791 | 100 | 60.627 | 187.587 | 99.8736 | 4.499 | 11.2193 | 0 | 99.4652 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-02-12 | 842 | 100 | 59.766 | 192.85 | 99.8812 | 4.6465 | 12.5263 | 0 | 98.7899 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-02-13 | 774 | 100 | 56.8075 | 159.469 | 100 | 4.505 | 11.9127 | 0 | 99.1354 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-02-17 | 802 | 100 | 54.338 | 207.068 | 99.8753 | 4.9585 | 12.6574 | 0 | 99.1589 | Pass | FAIL | Pass | Pass | Pass | Pass |
| 2026-02-18 | 813 | 100 | 56.238 | 176.904 | 99.754 | 4.801 | 12.6831 | 0.123 | 98.3734 | Pass | Pass | Pass | Pass | Pass | FAIL |
| 2026-02-19 | 809 | 100 | 56.386 | 231.875 | 99.8764 | 4.83 | 13.9823 | 0 | 99.3617 | Pass | FAIL | Pass | Pass | Pass | Pass |
| 2026-02-20 | 807 | 100 | 56.63 | 248.291 | 99.8761 | 4.766 | 14.4812 | 0 | 98.7832 | Pass | FAIL | Pass | Pass | Pass | Pass |
| 2026-02-23 | 779 | 100 | 54.794 | 161.778 | 99.8716 | 4.873 | 11.8886 | 0 | 99.0412 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-02-24 | 812 | 97.0328 | 54.228 | 202.537 | 96.6749 | 4.8385 | 12.4459 | 0.2463 | 94.8035 | FAIL | FAIL | FAIL | Pass | Pass | FAIL |
| 2026-02-25 | 856 | 100 | 55.9975 | 214.67 | 99.6495 | 4.9035 | 13.786 | 0.2336 | 98.3279 | Pass | FAIL | Pass | Pass | Pass | FAIL |
| 2026-02-26 | 827 | 100 | 55.778 | 172.219 | 99.8791 | 4.896 | 14.9559 | 0.1209 | 98.211 | Pass | Pass | Pass | Pass | Pass | FAIL |
| 2026-02-27 | 873 | 100 | 57.374 | 230.1 | 99.7709 | 4.83 | 12.1223 | 0 | 99.2965 | Pass | FAIL | Pass | Pass | Pass | Pass |
| 2026-03-02 | 819 | 100 | 57.34 | 198.279 | 99.8779 | 4.885 | 15.4388 | 0 | 99.3858 | Pass | Pass | Pass | FAIL | Pass | Pass |
| 2026-03-03 | 801 | 100 | 55.357 | 178.856 | 100 | 4.815 | 14.406 | 0 | 99.5631 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-03-04 | 776 | 100 | 57.63 | 204.58 | 100 | 4.833 | 11.8677 | 0 | 99.6086 | Pass | FAIL | Pass | Pass | Pass | Pass |
| 2026-03-05 | 842 | 100 | 55.867 | 190.043 | 100 | 4.851 | 14.6095 | 0 | 99.2212 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-03-06 | 846 | 100 | 55.846 | 182.336 | 99.8818 | 4.917 | 12.4627 | 0.1182 | 99.3422 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-03-09 | 810 | 100 | 55.188 | 196.492 | 100 | 4.8145 | 12.9746 | 0 | 98.8771 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-03-10 | 832 | 100 | 55.6795 | 243.079 | 100 | 4.8635 | 13.8724 | 0 | 98.8884 | Pass | FAIL | Pass | Pass | Pass | Pass |
| 2026-03-11 | 870 | 88.2468 | 54.692 | 183.595 | 90.1149 | 4.8495 | 14.4311 | 0 | 95.3225 | FAIL | Pass | FAIL | Pass | Pass | FAIL |
| 2026-03-12 | 814 | 100 | 54.443 | 180.177 | 100 | 4.932 | 13.1932 | 0 | 99.1427 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-03-13 | 823 | 100 | 54.819 | 238.039 | 99.8785 | 4.921 | 13.9986 | 0 | 99.4159 | Pass | FAIL | Pass | Pass | Pass | Pass |
| 2026-03-16 | 780 | 100 | 57.676 | 238.565 | 99.7436 | 4.8465 | 13.7893 | 0.1282 | 99.2764 | Pass | FAIL | Pass | Pass | Pass | Pass |
| 2026-03-17 | 800 | 100 | 54.1845 | 200.777 | 99.875 | 4.9975 | 15.0741 | 0 | 99.1852 | Pass | FAIL | Pass | FAIL | Pass | Pass |
| 2026-03-18 | 827 | 100 | 56.399 | 192.701 | 100 | 4.879 | 14.05 | 0 | 98.6244 | Pass | Pass | Pass | Pass | Pass | Pass |
| 2026-03-19 | 860 | 100 | 55.601 | 230.097 | 98.7209 | 4.849 | 12.838 | 1.2791 | 98.7043 | Pass | FAIL | FAIL | Pass | FAIL | Pass |
| 2026-03-20 | 780 | 100 | 54.329 | 206.537 | 99.7436 | 4.9345 | 13.9336 | 0 | 98.3439 | Pass | FAIL | Pass | Pass | Pass | FAIL |
| 2026-03-23 | 845 | 100 | 56.629 | 207.86 | 99.7633 | 4.95 | 13.3162 | 0 | 99.3509 | Pass | FAIL | Pass | Pass | Pass | Pass |
| 2026-03-24 | 819 | 100 | 54.81 | 211.117 | 99.6337 | 4.914 | 14.7317 | 0.3663 | 98.5094 | Pass | FAIL | Pass | Pass | Pass | Pass |
| 2026-03-25 | 861 | 100 | 56.8315 | 208.318 | 99.8839 | 4.893 | 13.164 | 0.1161 | 98.3779 | Pass | FAIL | Pass | Pass | Pass | FAIL |

… (5 more rows and more columns in the original file)

**Sheet: Events**

| In-session outages, blocks and slowdowns, Q1 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Times are shown in UTC (as logged) and Chicago. An outage follows TSM-04 M1. A block is orders refused by a limit; TSM-04 counts it under M5, not as an outage. Orders affected are orders due that the venue did not accept within 2 s, except E6 where they are the orders sent through the slow queue. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The search: every run of two or more missed orders in every instrument (none lasted under 10 minutes); every instrument with more than one refusal in 10 minutes; and the median acknowledgement by gateway in every 5-minute window against the Q2 thresholds. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Type | Date | Start UTC | End UTC | Start Chicago | End Chicago | Minutes | Instruments | System | Orders affected | never sent | sent late | sent, no acceptance | refused | Contracts not filled |
| E1 | Outage | 2026-01-14 | 16:07:34 | 16:24:10 | 10:07:34 | 10:24:10 | 16.6052 | ES NQ RTY ZF ZN ZB MFS | GW-A | 36 | 0 | 36 | 0 | 0 | 0 |
| E2 | Outage | 2026-02-05 | 18:45:15 | 19:25:30 | 12:45:15 | 13:25:30 | 40.2635 | MFS | GW-A, ICE session | 13 | 5 | 8 | 0 | 0 | 20 |
| E3 | Outage | 2026-02-24 | 19:09:15 | 19:37:48 | 13:09:15 | 13:37:48 | 28.5513 | ZF ZN ZB | GW-B | 24 | 0 | 0 | 24 | 0 | 241 |
| E4 | Outage | 2026-03-11 | 16:12:53 | 16:59:48 | 11:12:53 | 11:59:48 | 46.9238 | ES NQ RTY ZF ZN ZB MFS | hx-01 (both gateways idle) | 86 | 30 | 56 | 0 | 0 | 273 |
| E5 | Block (refusals) | 2026-03-19 | 15:33:02 | 16:08:16 | 10:33:02 | 11:08:16 | 35.2351 | ES (buys) | FCM position limit, via GW-A | 11 | 0 | 0 | 0 | 11 | 27 |
| E6 | Slowdown | 2026-03-26 | 19:31:00 | 20:00:00 | 14:31:00 | 15:00:00 | 29 | ZF ZN ZB | GW-B (FCM order router) | 41 | 0 | 0 | 0 | 0 | 0 |
| All six are reportable events for paging under TSM-04 s.5. In E5, two of the 11 refused orders were accepted at 16:08 when the limit was reset; the other nine were dropped. Orders missed one at a time are in Single\_orders. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Left out because they fell outside the session: INC-2602 (Saturday drill), INC-2604 (overnight file), INC-2605 (network change before the open on 2 March). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| For E1 to E4 the event runs from the first instrument's start to the last instrument's end. Minutes by instrument, which feed M1, are in Outage\_detail. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| E5, had it been counted as an outage, would have added 35.2 instrument-minutes and taken March M1 from 99.47 to 99.41. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Outage\_detail**

| Outages by instrument: the source of M1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Start is the due time of the first order missed. End is the venue's next acceptance in that instrument (the order named). Minutes = end less start. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Event | Date | Instrument | Gateway | Start UTC | End UTC | Order ending it | Orders missed | never sent | sent | Minutes | Contracts due | Contracts filled | Month |
| E1 | 2026-01-14 | ZB | GW-A | 16:07:34 | 16:24:10.307566 | H0114-0208 | 5 | 0 | 5 | 16.6051 | 25 | 25 | 2026-01 |
| E1 | 2026-01-14 | ZF | GW-A | 16:07:34 | 16:24:10.144122 | H0114-0201 | 5 | 0 | 5 | 16.6024 | 55 | 55 | 2026-01 |
| E1 | 2026-01-14 | ES | GW-A | 16:07:36 | 16:24:10.172285 | H0114-0204 | 5 | 0 | 5 | 16.5695 | 60 | 60 | 2026-01 |
| E1 | 2026-01-14 | ZN | GW-A | 16:07:43 | 16:24:10.259770 | H0114-0206 | 5 | 0 | 5 | 16.4543 | 80 | 80 | 2026-01 |
| E1 | 2026-01-14 | NQ | GW-A | 16:07:44 | 16:24:10.154056 | H0114-0203 | 5 | 0 | 5 | 16.4359 | 15 | 15 | 2026-01 |
| E1 | 2026-01-14 | MFS | GW-A | 16:09:06 | 16:24:10.162822 | H0114-0202 | 6 | 0 | 6 | 15.0694 | 36 | 36 | 2026-01 |
| E1 | 2026-01-14 | RTY | GW-A | 16:10:16 | 16:24:10.126338 | H0114-0200 | 5 | 0 | 5 | 13.9021 | 30 | 30 | 2026-01 |
| E2 | 2026-02-05 | MFS | GW-A | 18:45:15 | 19:25:30.806410 | H0205-0584 | 13 | 5 | 8 | 40.2634 | 68 | 48 | 2026-02 |
| E3 | 2026-02-24 | ZB | GW-B | 19:09:15 | 19:37:48.080567 | H0224-0625 | 9 | 0 | 9 | 28.5513 | 35 | 0 | 2026-02 |
| E3 | 2026-02-24 | ZF | GW-B | 19:10:01 | 19:36:50.067913 | H0224-0622 | 8 | 0 | 8 | 26.8178 | 126 | 0 | 2026-02 |
| E3 | 2026-02-24 | ZN | GW-B | 19:11:16 | 19:36:54.079895 | H0224-0623 | 7 | 0 | 7 | 25.6347 | 80 | 0 | 2026-02 |
| E4 | 2026-03-11 | RTY | GW-B | 16:12:53 | 16:59:48.186715 | H0311-0390 | 12 | 4 | 8 | 46.9198 | 84 | 60 | 2026-03 |
| E4 | 2026-03-11 | ES | GW-A | 16:12:55 | 16:59:48.409511 | H0311-0397 | 13 | 4 | 9 | 46.8902 | 65 | 45 | 2026-03 |
| E4 | 2026-03-11 | NQ | GW-A | 16:13:20 | 16:59:48.425019 | H0311-0398 | 13 | 5 | 8 | 46.4738 | 57 | 32 | 2026-03 |
| E4 | 2026-03-11 | ZF | GW-B | 16:13:29 | 16:59:48.114427 | H0311-0388 | 12 | 5 | 7 | 46.3186 | 178 | 98 | 2026-03 |
| E4 | 2026-03-11 | MFS | GW-A | 16:15:03 | 16:59:48.230537 | H0311-0391 | 12 | 4 | 8 | 44.7538 | 64 | 48 | 2026-03 |
| E4 | 2026-03-11 | ZB | GW-B | 16:15:03 | 16:59:48.219877 | H0311-0392 | 12 | 4 | 8 | 44.7537 | 72 | 48 | 2026-03 |
| E4 | 2026-03-11 | ZN | GW-B | 16:15:03 | 16:59:48.130683 | H0311-0389 | 12 | 4 | 8 | 44.7522 | 220 | 136 | 2026-03 |
| Total |   |   |   |   |   |   | 159 | 35 | 124 | 553.768 | 1350 | 816 |   |

**Sheet: Single\_orders**

| Orders missed one at a time (52) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Orders due that the venue did not accept within 2 s and that belong to none of the six events. They count in M3, and the 23 refusals in M5. None is an outage under M1. |   |   |   |   |   |   |   |   |   |   |
| The 15 marked "no answer" have no acceptance, refusal, fill or cancel in the execution reports. The logs do not settle whether the venue ever held them. The FCM should confirm their final state. |   |   |   |   |   |   |   |   |   |   |
| Date | Cycle | Instrument | Gateway | Parent | Order ID | Due UTC | Contracts | What happened | Seconds to accept | Filled |
| 2026-01-05 | 12 | RTY | GW-A | P0105-12-RTY | H0105-0672 | 20:12:01 | 6 | Refused: instrument paused |   | 0 |
| 2026-01-06 | 11 | NQ | GW-A | P0106-11-NQ | H0106-0631 | 19:53:33 | 4 | Refused: instrument paused |   | 0 |
| 2026-01-13 | 4 | ES | GW-A | P0113-04-ES | H0113-0229 | 16:00:03 | 8 | Refused: price outside FCM band |   | 0 |
| 2026-01-20 | 9 | MFS | GW-A | P0120-09-MFS | H0120-0524 | 18:40:06 | 3 | No answer |   | 0 |
| 2026-01-20 | 10 | RTY | GW-A | P0120-10-RTY | H0120-0599 | 19:15:15 | 3 | Slow: accepted late | 5.7341 | 3 |
| 2026-01-20 | 12 | ZN | GW-A | P0120-12-ZN | H0120-0721 | 20:15:15 | 10 | No answer |   | 0 |
| 2026-01-21 | 4 | ZB | GW-A | P0121-04-ZB | H0121-0245 | 16:03:16 | 4 | Refused: price outside FCM band |   | 0 |
| 2026-01-21 | 8 | RTY | GW-A | P0121-08-RTY | H0121-0485 | 18:11:21 | 5 | Refused: unknown security |   | 0 |
| 2026-01-26 | 4 | MFS | GW-A | P0126-04-MFS | H0126-0244 | 16:06:46 | 9 | Slow: accepted late | 3.2737 | 9 |
| 2026-01-26 | 13 | RTY | GW-A | P0126-13-RTY | H0126-0749 | 20:44:10 | 8 | No answer |   | 0 |
| 2026-01-28 | 10 | ES | GW-A | P0128-10-ES | H0128-0592 | 19:21:08 | 4 | Refused: price outside FCM band |   | 0 |
| 2026-02-02 | 9 | ZN | GW-A | P0202-09-ZN | H0202-0499 | 18:46:55 | 11 | No answer |   | 0 |
| 2026-02-03 | 12 | NQ | GW-A | P0203-12-NQ | H0203-0693 | 20:03:27 | 3 | No answer |   | 0 |
| 2026-02-04 | 8 | ZB | GW-A | P0204-08-ZB | H0204-0470 | 18:13:22 | 4 | Refused: limit price not on tick |   | 0 |
| 2026-02-05 | 3 | MFS | GW-A | P0205-03-MFS | H0205-0136 | 15:30:05 | 5 | Refused: price outside FCM band |   | 0 |
| 2026-02-05 | 12 | RTY | GW-A | P0205-12-RTY | H0205-0679 | 20:03:26 | 5 | Slow: accepted late | 2.1251 | 5 |
| 2026-02-09 | 12 | ZB | GW-A | P0209-12-ZB | H0209-0704 | 20:23:25 | 5 | No answer |   | 0 |
| 2026-02-10 | 9 | RTY | GW-A | P0210-09-RTY | H0210-0496 | 18:30:16 | 6 | Refused: price outside FCM band |   | 0 |
| 2026-02-10 | 11 | ZN | GW-A | P0210-11-ZN | H0210-0625 | 19:46:55 | 21 | Refused: unknown security |   | 0 |
| 2026-02-11 | 1 | ZF | GW-A | P0211-01-ZF | H0211-0053 | 14:47:18 | 11 | Slow: accepted late | 2.7817 | 11 |
| 2026-02-12 | 9 | ZB | GW-A | P0212-09-ZB | H0212-0554 | 18:56:16 | 8 | No answer |   | 0 |
| 2026-02-17 | 3 | ZB | GW-B | P0217-03-ZB | H0217-0139 | 15:30:02 | 3 | Slow: accepted late | 4.9576 | 3 |
| 2026-02-18 | 11 | ZN | GW-B | P0218-11-ZN | H0218-0595 | 19:30:07 | 8 | Refused: price outside FCM band |   | 0 |
| 2026-02-18 | 13 | RTY | GW-A | P0218-13-RTY | H0218-0732 | 20:35:44 | 7 | No answer |   | 0 |
| 2026-02-19 | 8 | NQ | GW-A | P0219-08-NQ | H0219-0429 | 18:00:05 | 5 | No answer |   | 0 |
| 2026-02-20 | 10 | ZB | GW-B | P0220-10-ZB | H0220-0573 | 19:21:17 | 10 | No answer after pending new |   | 0 |
| 2026-02-23 | 1 | ZF | GW-B | P0223-01-ZF | H0223-0054 | 14:52:13 | 16 | No answer after pending new |   | 0 |
| 2026-02-24 | 1 | ZB | GW-B | P0224-01-ZB | H0224-0084 | 14:58:16 | 6 | No answer after pending new |   | 0 |
| 2026-02-24 | 4 | RTY | GW-A | P0224-04-RTY | H0224-0248 | 16:22:39 | 8 | Refused: price outside FCM band |   | 0 |
| 2026-02-24 | 13 | RTY | GW-A | P0224-13-RTY | H0224-0799 | 20:53:35 | 4 | Refused: limit price not on tick |   | 0 |
| 2026-02-25 | 7 | ZN | GW-B | P0225-07-ZN | H0225-0415 | 17:43:34 | 30 | Refused: price outside FCM band |   | 0 |
| 2026-02-25 | 10 | ZN | GW-B | P0225-10-ZN | H0225-0592 | 19:12:00 | 10 | Refused: instrument paused |   | 0 |
| 2026-02-25 | 10 | ZF | GW-B | P0225-10-ZF | H0225-0626 | 19:26:50 | 11 | Slow: accepted late | 3.2706 | 11 |
| 2026-02-26 | 11 | MFS | GW-A | P0226-11-MFS | H0226-0640 | 19:51:11 | 5 | Refused: instrument paused |   | 0 |
| 2026-02-27 | 1 | ZF | GW-B | P0227-01-ZF | H0227-0038 | 14:42:50 | 14 | Slow: accepted late | 7.7909 | 14 |
| 2026-02-27 | 4 | MFS | GW-A | P0227-04-MFS | H0227-0217 | 16:03:57 | 6 | Slow: accepted late | 5.7993 | 6 |
| 2026-03-02 | 5 | ZF | GW-B | P0302-05-ZF | H0302-0296 | 16:33:04 | 14 | Slow: accepted late | 5.9779 | 14 |
| 2026-03-06 | 11 | ZB | GW-B | P0306-11-ZB | H0306-0656 | 19:48:19 | 3 | Refused: limit price not on tick |   | 0 |
| 2026-03-13 | 4 | ES | GW-A | P0313-04-ES | H0313-0226 | 15:06:12 | 6 | Slow: accepted late | 3.9859 | 6 |
| 2026-03-16 | 3 | ZB | GW-B | P0316-03-ZB | H0316-0209 | 14:51:01 | 4 | Slow: accepted late | 3.2434 | 4 |
| 2026-03-16 | 5 | RTY | GW-A | P0316-05-RTY | H0316-0323 | 15:51:02 | 8 | Refused: unknown security |   | 0 |
| 2026-03-17 | 13 | ES | GW-A | P0317-13-ES | H0317-0732 | 19:36:28 | 7 | Slow: accepted late | 7.5805 | 7 |
| 2026-03-20 | 2 | ES | GW-A | P0320-02-ES | H0320-0088 | 14:00:02 | 5 | No answer |   | 0 |
| 2026-03-20 | 5 | NQ | GW-A | P0320-05-NQ | H0320-0305 | 15:54:15 | 3 | Slow: accepted late | 4.5486 | 3 |
| 2026-03-23 | 3 | NQ | GW-A | P0323-03-NQ | H0323-0230 | 14:56:58 | 3 | No answer |   | 0 |
| 2026-03-23 | 11 | MFS | GW-A | P0323-11-MFS | H0323-0676 | 18:56:25 | 5 | No answer |   | 0 |
| 2026-03-24 | 2 | MFS | GW-A | P0324-02-MFS | H0324-0143 | 14:27:13 | 6 | Refused: instrument paused |   | 0 |
| 2026-03-24 | 8 | ZB | GW-B | P0324-08-ZB | H0324-0431 | 17:03:52 | 5 | Refused: limit price not on tick |   | 0 |
| 2026-03-24 | 12 | ZF | GW-B | P0324-12-ZF | H0324-0705 | 19:24:06 | 6 | Refused: limit price not on tick |   | 0 |
| 2026-03-25 | 7 | ZF | GW-B | P0325-07-ZF | H0325-0410 | 16:33:55 | 9 | Refused: instrument paused |   | 0 |
| 2026-03-27 | 2 | ZF | GW-B | P0327-02-ZF | H0327-0143 | 14:24:27 | 17 | Slow: accepted late | 8.2238 | 17 |
| 2026-03-31 | 11 | ZN | GW-B | P0331-11-ZN | H0331-0658 | 18:56:44 | 11 | Refused: price outside FCM band |   | 0 |

**Sheet: Gateways**

| GW-A and GW-B compared: the evidence in the 7 April paper, re-worked |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Venue acknowledgement is measured to 150=0 for both gateways. "Open" is cycle 1 (08:30 to 09:00 Chicago) and "close" is cycle 13 (14:30 to 15:00). |   |   |   |   |   |   |   |
| 1. The paper's table (17 February to 31 March), as published and as measured under TSM-04 |   |   |   |   |   |   |   |
|   | GW-A published | GW-B published | GW-A measured | GW-B measured | Measured change |   | Why it moved |
| Acknowledgement p50, ms | 64.2 | 42 | 65.146 | 48.9025 | -0.2493 |   | The dashboard times GW-B to the FCM's receipt, not the venue's acceptance. It also includes refusals. |
| Acknowledgement p99, ms | 209.7 | 46.3 | 210.245 | 214.109 | 0.0184 |   | As above. Both gateways are over the 200 ms target. |
| Internal latency p50, ms | 4.57 | 2.88 | 4.569 | 5.2007 | 0.1383 |   | GW-B clock about 3 ms behind from 2 March. Corrected, GW-B is the slower of the two (estimate). |
| Internal latency p99, ms | 12.83 | 12.43 | 12.8334 | 14.775 | 0.1513 |   | As above. |
| Orders due refused | 299 | 8 | 16 | 8 |   |   | 294 of GW-A's 299 are repeats of 11 ES orders stopped by the FCM's own position limit on 19 March. GW-B goes through the same FCM. |
| Outages of the gateway itself | 0 | 0 | 0 | 1 |   |   | GW-B lost all three Treasury contracts for 26 to 29 minutes on 24 February (E3). It is not in the incident log. E4 (11 March) was upstream of both gateways. |
| 2. Treasury futures before and after they moved: same instruments, GW-A 2 January to 13 February, GW-B 17 February to 31 March |   |   |   |   |   |   |   |
|   | p50 on GW-A | p50 on GW-B | p99 on GW-A | p99 on GW-B | Change p50 | Change p99 | Reading |
| Cycles 2 to 12 | 54.834 | 47.323 | 92.7331 | 74.1567 | -0.137 | -0.2003 | GW-B is faster through the middle of the day. |
| Open and close | 61.583 | 85.3 | 140.22 | 362.245 | 0.3851 | 1.5834 | GW-B is slower at the open and close, and its slow orders are far slower. |
| Open and close, without 26 March | 61.583 | 84.9205 | 140.22 | 333.006 | 0.379 | 1.3749 | The result does not depend on the 26 March slowdown. |
| Check: equity index on GW-A, open and close, same two periods | 91.016 | 91.7425 | 322.2 | 320.327 | 0.008 | -0.0058 | Here both columns are GW-A, before and after 17 February. No change, so a general slowing of the market does not explain the Treasury result. |
| Orders over 200 ms, Treasuries, open and close | 0.0024 | 0.0571 |   |   |   |   | Share of accepted orders slower than 200 ms: GW-A, then GW-B. |
| 3. The RTY pilot, 9 to 31 March |   |   |   |   |   |   |   |
|   | p50 GW-A | p50 GW-B | p99 GW-A | p99 GW-B | Change p50 | Change p99 | Reading |
| As published | 61.1 | 42 | 239.4 | 45.9 | -0.3126 | -0.8083 | From the paper, section 3. |
| Measured to the venue, cycles as the pilot split them | 61.152 | 47.653 | 239.595 | 79.3611 | -0.2207 | -0.6688 | Cycles 1 and 13 are both odd, so GW-A carried every open and every close and GW-B none. |
| Like for like: cycles 2 to 12 only | 54.783 | 47.653 | 100.748 | 79.3611 | -0.1301 | -0.2123 | The fair comparison. GW-B is faster, by far less than published. It says nothing about the open and close. |
| 4. What has been tried on GW-B: orders due in open and close cycles and in the rest of the day |   |   |   |   |   |   |   |
| Instrument | Open | Cycles 2-12 | Close | Gateway outages met |   |   | Note |
| ES | 0 | 0 | 0 | 0 |   |   | No order has ever gone through GW-B |
| NQ | 0 | 0 | 0 | 0 |   |   | No order has ever gone through GW-B |
| RTY | 0 | 859 | 0 | 0 |   |   | Never at the open or close |
| ZF | 364 | 2819 | 421 | 1 |   |   | Since 17 February |
| ZN | 407 | 2779 | 418 | 1 |   |   | Since 17 February |
| ZB | 390 | 2901 | 418 | 1 |   |   | Since 17 February |
| MFS | 0 | 0 | 0 | 0 |   |   | No order has ever gone through GW-B |
| 5. Where the slow orders are: accepted orders over 200 ms, by month |   |   |   |   |   |   |   |
| Month | GW-A open/close | GW-A rest | GW-B open/close | GW-B rest | All | Open/close share |   |
| Jan 2026 | 117 | 2 | 0 | 0 | 119 | 0.9832 |   |
| Feb 2026 | 106 | 2 | 33 | 2 | 143 | 0.972 |   |
| Mar 2026 | 114 | 2 | 105 | 3 | 224 | 0.9777 |   |
| Q1 2026 | 337 | 6 | 138 | 5 | 486 | 0.9774 |   |
| 6. Platform acknowledgement either side of the 17 February cutover |   |   |   |   |   |   |   |
|   | p50, ms | p99, ms |   |   |   |   |   |
| 2 January to 13 February | 58.298 | 180.797 |   |   |   |   |   |
| 17 February to 31 March | 55.685 | 211.537 |   |   |   |   |   |
| March | 55.649 | 211.071 |   |   |   |   |   |
| March without E6 | 55.616 | 206.695 |   |   |   |   |   |
| 7. Cost of the choices on GW-A (7 April paper, section 4) |   |   |   |   |   |   |   |
| Choice | Months | \$ a month | Total \$ |   |   |   | Note |
| Let support lapse on 30 April | 0 | 0 | 0 |   |   |   | Session IDs handed back. About ten weeks to certify new ones, so early July at the soonest. |
| One three-month extension, May to July | 3 | 21900 | 65700 |   |   |   | Recommended. \$3,300 a month dearer than the 12-month rate, \$157,500 less in total. |
| Renew for twelve months | 12 | 18600 | 223200 |   |   |   | Commits past the point at which the tests should settle the matter. |

**Sheet: Clock**

| GW-B clock from 2 March, and the correction made to M4 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| M4 is the gap between two clocks: hx-01 at the start, the gateway host at the end. On 2 March (CHG-0131) gwb-01 lost its precise time source and moved to the data-centre NTP pool. The audit has since read it 2.5 to 3.35 ms behind the reference. The audit alarm is at 5 ms, so every reading says OK. |   |   |   |   |   |   |   |   |   |   |
| Correction: for GW-B messages from 2 March, the audit offset at the time of the message, interpolated between hourly readings, is taken off the gateway time. Test of it: an order cannot cross faster than the physical minimum. In February the daily fastest was 3.9 to 4.0 ms. As logged in March it … |   |   |   |   |   |   |   |   |   |   |
| It is an estimate: between readings the clock can wander (leaving out each reading in turn and predicting it from its neighbours misses by 0.1 ms typically and 0.29 ms at most). That is too small to move M4 across its 15 ms target. M2 is not affected: both its ends are stamped by the same host. M3 … |   |   |   |   |   |   |   |   |   |   |
| Date | Orders | Audit low, us | Audit mean, us | Audit high, us | Fastest as logged, ms | Fastest corrected, ms | p50 as logged, ms | p50 corrected, ms | p99 as logged, ms | p99 corrected, ms |
| 2026-02-17 | 368 | -8 | 15.8182 | 57 | 4.035 | 4.035 | 5.1865 | 5.1865 | 18.3781 | 18.3781 |
| 2026-02-18 | 332 | -28 | 3.0909 | 41 | 4.016 | 4.016 | 5.1535 | 5.1535 | 10.953 | 10.953 |
| 2026-02-19 | 331 | -25 | 7.8182 | 48 | 3.985 | 3.985 | 5.178 | 5.178 | 14.0366 | 14.0366 |
| 2026-02-20 | 341 | -9 | 13 | 37 | 3.963 | 3.963 | 5.241 | 5.241 | 16.0164 | 16.0164 |
| 2026-02-23 | 355 | -31 | 12.7273 | 30 | 3.98 | 3.98 | 5.198 | 5.198 | 12.758 | 12.758 |
| 2026-02-24 | 331 | 0 | 13.9091 | 39 | 3.96 | 3.96 | 5.2 | 5.2 | 13.1057 | 13.1057 |
| 2026-02-25 | 382 | -33 | -0.0909 | 62 | 3.932 | 3.932 | 5.146 | 5.146 | 14.5476 | 14.5476 |
| 2026-02-26 | 348 | -15 | 18.0909 | 54 | 3.954 | 3.954 | 5.192 | 5.192 | 16.6515 | 16.6515 |
| 2026-02-27 | 369 | -24 | 20.0909 | 66 | 4.036 | 4.036 | 5.235 | 5.235 | 12.0284 | 12.0284 |
| 2026-03-02 | 337 | -3063 | -2728.45 | -2486 | 1.174 | 3.9727 | 2.45 | 5.194 | 12.5468 | 15.2833 |
| 2026-03-03 | 368 | -3130 | -2749.73 | -2548 | 1.201 | 4.0147 | 2.6175 | 5.2959 | 12.403 | 15.1193 |
| 2026-03-04 | 322 | -3307 | -3144.36 | -2903 | 0.808 | 3.9812 | 1.9465 | 5.1151 | 9.0949 | 12.3031 |
| 2026-03-05 | 342 | -3192 | -2919.18 | -2751 | 0.949 | 4.0544 | 2.309 | 5.2483 | 11.735 | 14.6471 |
| 2026-03-06 | 350 | -3350 | -3114.45 | -2959 | 0.814 | 3.9988 | 2.04 | 5.1797 | 11.6275 | 14.6983 |
| 2026-03-09 | 392 | -3293 | -3055.18 | -2568 | 0.8 | 3.9371 | 2 | 5.1853 | 10.1031 | 13.2836 |
| 2026-03-10 | 405 | -3169 | -2969.73 | -2651 | 0.938 | 3.9839 | 2.116 | 5.0572 | 12.3936 | 15.3452 |
| 2026-03-11 | 403 | -3350 | -3097.73 | -2913 | 0.734 | 3.9451 | 2.085 | 5.2026 | 13.2575 | 16.5318 |
| 2026-03-12 | 403 | -3182 | -2973 | -2633 | 0.931 | 3.9893 | 2.221 | 5.2217 | 10.949 | 14.005 |
| 2026-03-13 | 442 | -3350 | -3100.73 | -2793 | 0.726 | 3.9789 | 2.291 | 5.1972 | 10.7499 | 13.6634 |
| 2026-03-16 | 395 | -3350 | -3254.55 | -3114 | 0.681 | 3.9906 | 1.867 | 5.1135 | 10.4643 | 13.8048 |
| 2026-03-17 | 425 | -3166 | -2745.27 | -2454 | 0.897 | 4.0198 | 2.547 | 5.2889 | 12.5447 | 15.1546 |
| 2026-03-18 | 413 | -3138 | -2828.64 | -2477 | 0.98 | 3.9142 | 2.311 | 5.1975 | 10.9556 | 13.6328 |
| 2026-03-19 | 396 | -3245 | -3028 | -2749 | 0.814 | 4.0158 | 2.18 | 5.2304 | 9.8177 | 12.957 |
| 2026-03-20 | 393 | -3269 | -3028.64 | -2811 | 0.763 | 4.0139 | 2.2 | 5.2087 | 12.8783 | 15.7536 |
| 2026-03-23 | 439 | -3350 | -3234.09 | -3020 | 0.624 | 3.9617 | 2.105 | 5.292 | 11.6867 | 14.9442 |
| 2026-03-24 | 410 | -2939 | -2782.09 | -2655 | 1.159 | 3.9433 | 2.423 | 5.1811 | 12.5206 | 15.324 |
| 2026-03-25 | 415 | -3249 | -3080.55 | -2877 | 0.931 | 4.0623 | 2.117 | 5.1756 | 9.5321 | 12.6295 |
| 2026-03-26 | 347 | -3350 | -3214.36 | -3063 | 0.606 | 3.956 | 1.995 | 5.2838 | 12.6155 | 15.9296 |
| 2026-03-27 | 406 | -3279 | -3122 | -3039 | 0.904 | 4.0042 | 2.1005 | 5.1836 | 10.734 | 13.8363 |
| 2026-03-30 | 405 | -3350 | -3201.36 | -2927 | 0.619 | 3.9571 | 1.904 | 5.1604 | 11.9208 | 15.1736 |
| 2026-03-31 | 394 | -3217 | -2983.64 | -2740 | 0.814 | 4 | 2.174 | 5.2488 | 9.47 | 12.4622 |
| M4 p99, ms |   | Mar 2026 | Q1 2026 |   |   |   |   |   |   |   |
| As logged |   | 12.3742 | 12.5731 |   |   |   |   |   |   |   |
| Corrected (reported) |   | 13.823 | 13.1593 |   |   |   |   |   |   |   |
| Corrected, 0.3 ms low |   | 13.7373 | 13.1035 |   |   |   |   |   |   |   |
| Corrected, 0.3 ms high |   | 13.9756 | 13.2612 |   |   |   |   |   |   |   |

**Sheet: Rules\_Q2**

| Paging rules for Q2 2026, in words (alert\_rules\_Q2\_2026.json) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Thresholds are set from Q1. The first four page; the last three raise a ticket for the next morning. |   |   |   |   |   |   |   |
| Rule | Name | Status | Fires when | Threshold | Window, min | Action | Why |
| PG-01 | Host heartbeat lost | Unchanged | A host has sent no heartbeat for more than 90 s | 90 s | event | page | Caught the GW-A crash in about a minute, with no false pages. It cannot see the other five events: the hosts were alive in all of them. |
| PG-02 | Slow venue acknowledgement | Replaced | Half the orders a gateway had accepted in the last 5 minutes took longer than the threshold (at least 4 orders) | GW-B 200 ms, GW-A 240 ms at the open (to 09:05) and from 14:30; 120 ms between | 5 | page | The old rule paged on the slowest single order, at 150 ms, across the platform. The open and close always have orders slower than that: 240 pages, none of use. It also timed GW-B to the FCM's receipt, so it could not see a slow GW-B. The median ignores one slow order. |
| PG-03 | Refusals in one instrument | Replaced | Two or more refusals in the same instrument within 10 minutes | more than 1 | 10 | page | The old rule paged on any single refusal (one refused order in a quiet 5 minutes is over 2%). 23 of its 26 pages were that. |
| PG-04 | Orders due not accepted by venue | New | In any instrument, two orders in a row are more than 2 s overdue with no acceptance from the venue and no refusal | more than 1 | event | page | This is the M1 definition of an outage, watched live. It starts from the schedule, so it sees an order that was never sent. One rule for the platform, so a fault in all seven instruments sends one page and not seven. |
| TK-01 | Host clock out of line | New | A clock audit reading is more than 1 ms from the reference | 1,000 us | hourly | ticket | The audit alarm is at 5 ms, a third of the M4 target. The fault from 2 March sat under it all month. |
| TK-02 | Day slow against M2 | New | A gateway's p99 for the day is over 200 ms | 200 ms | day | ticket | Keeps sight of slow opens and closes without waking anyone. |
| TK-03 | Single orders missed | New | An order due was not accepted within 2 s, outside a paged event, not a refusal | more than 0 | day | ticket | One-off slow or unanswered orders. Someone should ask the FCM about the unanswered ones. |
| Before these can go live: (1) metrics\_job.sql must time acknowledgement to 150=0; (2) PG-04 needs the parent schedule fed to the alert engine; (3) the evaluation interval must be settled. The current file says 60 seconds, but every PG-02 and PG-03 page in Q1 was sent on a five-minute mark. The … |   |   |   |   |   |   |   |
| PG-02 thresholds were fitted to Q1. The open and close limits leave 16% (GW-B) and 20% (GW-A) above the highest normal reading. They need re-checking if RTY or other equity index orders start to use GW-B at the open and close. No midday slowdown happened in Q1, so the 120 ms limit is tested for … |   |   |   |   |   |   |   |
| PG-04 waits for a second order to fall due. Slices are 2 to 4.3 minutes apart within a parent, so it pages within about 6 minutes. If an instrument has no parent in the next cycle it waits for the next order due. That gap was over 8 minutes after 0.7% of orders in Q1. |   |   |   |   |   |   |   |

**Sheet: Backtest**

| Back-test of the paging rules against Q1 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Each rule was run minute by minute over all 61 sessions using only what the logs would have shown by then. Repeats within 15 minutes are suppressed, as in the file. The replay was first proved on the current rules: it gives 266 PG-02 and PG-03 pages against 266 in the page log; 264 match to the … |   |   |   |   |   |   |   |   |
| 1. Would each reportable event have paged, and how soon? (Minutes from the event's start under TSM-04 s.5; limit 10) |   |   |   |   |   |   |   |   |
| Event | Q1 actual: rule | Q1 actual: minutes | Q2 rules: first to page | Q2: minutes, checked every 60 s | Q2: minutes, checked every 5 min | Within 10 min? | Q2 pages in the event | Q1 pages in the event |
| E1 14 Jan GW-A crash | PG-01 | 1.0667 | PG-01 | 1.0667 | 1.0667 | Yes | 2 | 1 |
| E2 5 Feb MFS session lost | none | missed | PG-04 | 3.75 | 4.75 | Yes | 3 | 0 |
| E3 24 Feb GW-B Treasuries | none | missed | PG-04 | 3.75 | 5.75 | Yes | 2 | 0 |
| E4 11 Mar orders stopped at source | none | missed | PG-04 | 4.1167 | 7.1167 | Yes | 3 | 0 |
| E5 19 Mar ES refused | PG-03 | 2.0167 | PG-03 | 0.9667 | 1.9667 | Yes | 3 | 3 |
| E6 26 Mar GW-B slow | none (see note) | missed | PG-02 | 15 | 19 | NO | 1 | 0 |
| Note on E6: the old PG-02 did page twice during it, at 19:40 and 19:55 UTC. It was reading ordinary closing orders on GW-A (its GW-B readings were about 42 ms), and the analyst marked both "No action". They are counted here as false pages. |   |   |   |   |   |   |   |   |
| 2. What each rule would have caught and what it would have cost |   |   |   |   |   |   |   |   |
| Rule | Events caught | Events caught within 10 min | Pages in events | False pages | All pages | False pages a week | Action |   |
| Current PG-01 | E1 | E1 | 1 | 0 | 1 | 0 | page |   |
| Current PG-02 | none | none | 0 | 240 | 240 | 18.8764 | page |   |
| Current PG-03 | E5 | E5 | 3 | 23 | 26 | 1.809 | page |   |
| Current rules together | 2 of 6 | 2 of 6 | 4 | 263 | 267 | 20.6854 | page |   |
| Q2 PG-01 | E1 | E1 | 1 | 0 | 1 | 0 | page |   |
| Q2 PG-02 | E6 | none | 1 | 0 | 1 | 0 | page |   |
| Q2 PG-03 | E5 | E5 | 3 | 0 | 3 | 0 | page |   |
| Q2 PG-04 | E1, E2, E3, E4 | E1, E2, E3, E4 | 9 | 0 | 9 | 0 | page |   |
| Q2 rules together | 6 of 6 | 5 of 6 | 14 | 0 | 14 | 0 | page | limit 1.0 a week |
| Q2 TK-01 | n/a | n/a |   | 22 | 22 |   | ticket | tickets, not limited |
| Q2 TK-02 | n/a | n/a |   | 38 | 38 |   | ticket | tickets, not limited |
| Q2 TK-03 | n/a | n/a |   | 23 | 23 |   | ticket | tickets, not limited |
| 3. The 26 March slowdown (E6) cannot be paged within 10 minutes from these logs |   |   |   |   |   |   |   |   |
| In the first ten minutes (to 19:41 UTC) GW-B orders were no slower than on an ordinary close. On 26 of 30 other closes the 10-minute median went as high or higher in the same ten minutes. Fill times show nothing either. |   |   |   |   |   |   |   |   |
| To test this, 114 rules were tried (window 3, 5, 10 or 15 minutes; median, p75, p90, p99, mean or worst; by gateway or by instrument), each set just low enough to have paged by 19:41. Watching only GW-B in the last half hour, the best of them would still have paged falsely 33 times on the other 30 … |   |   |   |   |   |   |   |   |
| PG-02 pages at 19:46, 15 minutes after the start in the incident log and 3 minutes after the first order slower than 200 ms. That is outside the 10 minutes in TSM-04 s.5. It is a departure, and needs the Committee's agreement in writing (TSM-04 s.6). |   |   |   |   |   |   |   |   |
| 4. How far can the PG-02 open and close limits move? |   |   |   |   |   |   |   |   |
| GW-A limit, ms | GW-B limit, ms | False pages in Q1 | E6 pages at (UTC) | Minutes from start |   |   |   |   |
| 180 | 150 | 7 | 19:46:00 | 15 |   |   |   |   |
| 200 | 160 | 1 | 19:46:00 | 15 |   |   |   |   |
| 220 | 180 | 0 | 19:46:00 | 15 |   |   |   |   |
| 240 | 200 | 0 | 19:46:00 | 15 | chosen |   |   |   |
| 260 | 220 | 0 | 19:47:00 | 16 |   |   |   |   |
| 280 | 240 | 0 | 19:47:00 | 16 |   |   |   |   |

**Sheet: Backtest\_pages**

| Every page the Q2 rules would have sent in Q1 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Checked every 60 seconds. The 267 pages sent under the current rules are in pages\_Q1\_2026.csv; the four that belong to an event are PG26-0034 and PG26-0229 to 0231. |   |   |   |   |   |   |   |   |
| Rule | Date | Sent UTC | Sent Chicago | Scope named | Value | Threshold | Event | Min. from start |
| PG-01 | 2026-01-14 | 16:08:38 | 10:08:38 | gwa-01 | 95 | 90 | E1 | 1.0667 |
| PG-04 | 2026-01-14 | 16:12:00 | 10:12:00 | ES, NQ, ZF, ZN, ZB | 2 | 1 | E1 | 4.4333 |
| PG-04 | 2026-02-05 | 18:49:00 | 12:49:00 | MFS | 2 | 1 | E2 | 3.75 |
| PG-04 | 2026-02-05 | 19:04:00 | 13:04:00 | MFS | 7 | 1 | E2 | 18.75 |
| PG-04 | 2026-02-05 | 19:19:00 | 13:19:00 | MFS | 11 | 1 | E2 | 33.75 |
| PG-04 | 2026-02-24 | 19:13:00 | 13:13:00 | ZB | 2 | 1 | E3 | 3.75 |
| PG-04 | 2026-02-24 | 19:28:00 | 13:28:00 | ZF, ZN, ZB | 7 | 1 | E3 | 18.75 |
| PG-04 | 2026-03-11 | 16:17:00 | 11:17:00 | NQ, ZF | 2 | 1 | E4 | 4.1167 |
| PG-04 | 2026-03-11 | 16:32:00 | 11:32:00 | ES, NQ, RTY, ZF, ZN, ZB, MFS | 6 | 1 | E4 | 19.1167 |
| PG-04 | 2026-03-11 | 16:47:00 | 11:47:00 | ES, NQ, RTY, ZF, ZN, ZB, MFS | 10 | 1 | E4 | 34.1167 |
| PG-03 | 2026-03-19 | 15:34:00 | 10:34:00 | ES | 2 | 1 | E5 | 0.9667 |
| PG-03 | 2026-03-19 | 15:49:00 | 10:49:00 | ES | 84 | 1 | E5 | 15.9667 |
| PG-03 | 2026-03-19 | 16:04:00 | 11:04:00 | ES | 110 | 1 | E5 | 30.9667 |
| PG-02 | 2026-03-26 | 19:46:00 | 14:46:00 | GW-B | 218.2 | 200 | E6 | 15 |

… (5 more sheets in the original file: Backtest\_evidence, Reperform, Not\_settled, Data\_orders\_due, Data\_messages)
