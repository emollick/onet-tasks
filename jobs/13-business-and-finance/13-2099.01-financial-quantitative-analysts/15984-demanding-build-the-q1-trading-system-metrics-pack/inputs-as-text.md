# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GW-B\_status\_and\_proposal\_2026-04-07.pdf

[Open the file](inputs/GW-B_status_and_proposal_2026-04-07.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
GW-B status and proposal to retire GW-A
Ryan Hall, Manager, Execution Platforms. 7 April 2026. For the Trading Systems Oversight Committee, 23
April 2026.
1. Proposal
Move ES, NQ, MFS and the rest of RTY to GW-B at the open on Monday 27 April, and shut GW-A down
after the close on Thursday 30 April. GW-B would then carry every order the hedging program sends.
2. How GW-B has done since 17 February
17 Feb to 31 Mar
GW-A
GW-B
Change
Orders sent
13,914
11,759
Acknowledgement p50, ms
64.2
42.0
-35%
Acknowledgement p99, ms
209.7
46.3
-78%
Internal latency p50, ms
4.57
2.88
-37%
Orders refused
299
8
Outages logged
0
0
Source: operations dashboard, By gateway page. GW-A had one outage before the cutover (INC-2601) and
one ICE session loss (INC-2603). GW-B has had one slow period, on 26 March (INC-2607), which is with the
FCM.
3. RTY pilot
Treasury futures are not the hardest test, so from 9 March RTY has been split between the two gateways.
Even-numbered cycles go to GW-B and odd-numbered cycles stay on GW-A. Same instrument, same days,
seventeen sessions:
RTY, 9 to 31 Mar
GW-A (odd)
GW-B (even)
Change
Acknowledgement p50, ms
61.1
42.0
-31%
Acknowledgement p99, ms
239.4
45.9
-81%
On this evidence the remaining equity index contracts can move without a further pilot.
4. Cost and timing
GW-A support with Larrabee Systems ends on 30 April. The choices are to let it lapse, to renew for twelve
months at $18,600 a month, or to take one three-month extension, May to July, at $21,900 a month.
Larrabee needs our answer in writing by Friday 24 April. GW-B hosting is $31,500 a month whatever it
carries.
Once GW-A is shut down its exchange session IDs are handed back. Getting new ones certified takes about
ten weeks.

--- page 2 of 2 ---
Appendix. GW-B release 2026.1, notes from the FCM
Item
Note
2026.1-03
TLS certificates renewed to January 2028.
2026.1-07
Session profile: ExecType 150=A reports are now passed through to the client (GW-A profile
does not pass them). Can be turned off on request.
2026.1-11
Net position limits can be viewed, not changed, from the client portal.
2026.1-12
Throttle raised from 50 to 100 messages a second per session.
2026.1-15
Cancel on disconnect is set to on for all sessions.
```

## TSM-04\_metrics\_standard\_rev6.docx

[Open the file](inputs/TSM-04_metrics_standard_rev6.docx) · Word document, 39 KB

Revision 6, effective 1 July 2025. Owner: Frances Gonzalez, Director, Hedging Systems and Analytics. Approved by the Trading Systems Oversight Committee on 19 June 2025.

#### 1 Purpose and scope

The variable annuity hedging program trades futures through an automated platform. This standard sets the metrics by which the Committee judges whether the platform is doing its job, and the rules for paging the on-call analyst. It covers the hedge engine (host hx-01), the in-house gateway GW-A (gwa-01), the gateway hosted by our futures commission merchant (FCM), GW-B (gwb-01), and the sessions behind them to CME Group and ICE Futures U.S.

Instruments: ES, NQ, RTY, ZF, ZN, ZB (CME Group) and MFS (ICE).

#### 2 Session and schedule

The program trades on New York Stock Exchange trading days from 08:30 to 15:00 Chicago time, 390 minutes. Logs are in UTC. The incident log is in Bellingham time.

The session is thirteen half-hour cycles. At the start of a cycle the engine may raise one parent order in each instrument. The parent is cut into equal slices that fall due at even intervals: slice k is due at first_due_utc plus (k - 1) times interval_s. A slice that has not gone when its cycle ends is dropped, and the engine works the shortfall into later parents. Each slice is one order due. A cycle in which an instrument needs no trade has no parent.

#### 3 Metrics

| Ref | Metric                        | Definition                                                                                                                                                                                                                                                                                                                                                                                                                                                          | Target                |
|-----|-------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|
| M1  | Availability                  | Share of scheduled instrument-minutes (instruments x session minutes) in which the instrument could be traded. An instrument is unavailable when two or more orders due in a row are not accepted by the venue within two seconds of falling due. The outage runs from the due time of the first of them to the next order the venue accepts in that instrument. Orders refused by a limit or price check count under M5 and do not make an instrument unavailable. | 99.50% or more        |
| M2  | Order acknowledgement latency | Time from an order leaving the gateway to the venue accepting it. The p50 and p99 of all orders accepted in the period.                                                                                                                                                                                                                                                                                                                                             | p99 of 200 ms or less |
| M3  | Timeliness                    | Share of orders due that the venue accepted within two seconds of their falling due.                                                                                                                                                                                                                                                                                                                                                                                | 99.50% or more        |
| M4  | Internal latency              | Time from the engine releasing an order to the gateway putting it on the wire. The p50 and p99 of all orders sent in the period.                                                                                                                                                                                                                                                                                                                                    | p99 of 15 ms or less  |
| M5  | Refusals                      | Share of orders due that were refused by the FCM or the venue.                                                                                                                                                                                                                                                                                                                                                                                                      | 0.50% or less         |
| M6  | Schedule completion           | Contracts filled as a share of contracts scheduled.                                                                                                                                                                                                                                                                                                                                                                                                                 | 98.50% or more        |

Each metric is reported for the month and for the quarter. The quarter is worked from the quarter's orders. Percentiles are interpolated linearly.

#### 4 Sources

| Log                     | What it holds                                                                                                                                                                                                                                                          |
|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Parent schedule         | One row per parent order: cycle, instrument, contract, size, number of slices, first due time, interval, gateway assigned.                                                                                                                                             |
| Order log               | One row per order message sent. decision_ts_utc is written by hx-01 when the engine releases the order. gw_out_ts_utc is written by the gateway host when the message goes out. If a slice is sent again it has a new order_id under the same parent and slice number. |
| Execution reports       | One row per execution report received, stamped by the gateway host. Columns are named with their FIX 4.4 tag.                                                                                                                                                          |
| Heartbeats              | One row per host per session. Each host process writes a beat every ten seconds.                                                                                                                                                                                       |
| Clock audit             | Hourly reading of each host clock against the reference receiver on the roof of the Holly Street building. offset_us is host minus reference, in microseconds. The audit alarms beyond 5,000.                                                                          |
| Page log                | Every page sent, with what the on-call analyst did about it.                                                                                                                                                                                                           |
| Incident and change log | Kept by Trading Systems Operations.                                                                                                                                                                                                                                    |

#### 5 Paging

A page wakes someone or takes them off other work, so it must mean something. The rules are reset each quarter and tested against the quarter just ended.

- Reportable events are: an outage, as defined in M1, of ten minutes or more in any instrument; orders in an instrument blocked by refusals for ten minutes or more; and any other slowdown or fault during the session that is entered in the incident log. An outage starts as M1 says, a block when the first order is refused, and anything else at the start time in the incident log.

- Every reportable event is to page within ten minutes of its start.

- Pages that do not belong to a reportable event are not to exceed one a week on average, taken over all rules together. Repeats of the same rule in the same scope within fifteen minutes are suppressed and not counted.

- A rule may use anything that can be worked out minute by minute from the logs in section 4. Conditions that do not merit a page may raise a ticket for the next morning. Tickets are not limited.

#### 6 Reporting

The pack goes to the Committee in the month after quarter end. Where a figure the Committee has already seen changes by more than rounding, the pack shows the old figure, the new figure and the reason. Departures from this standard need the Committee's agreement and are put to it in writing.

#### 7 Revisions

| Rev. | Date     | Change                                                      |
|------|----------|-------------------------------------------------------------|
| 4    | Jan 2024 | M6 added. MFS added to instruments.                         |
| 5    | Nov 2024 | Paging limits added.                                        |
| 6    | Jul 2025 | GW-B brought into scope. M1 restated in instrument-minutes. |

## alert\_rules\_current.json

[Open the file](inputs/alert_rules_current.json) · JSON data, 2 KB

```
{
  "file": "alert_rules.json",
  "version": "2025-Q4",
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
      "name": "Slow acknowledgement",
      "measure": "ack_ms as computed in metrics_job.sql",
      "scope": "platform",
      "window_min": 5,
      "statistic": "p99",
      "operator": ">",
      "threshold": 150,
      "min_orders": 1,
      "for_windows": 1,
      "session_ct": "08:30-15:00",
      "action": "page"
    },
    {
      "id": "PG-03",
      "name": "Refusals",
      "measure": "refused orders as percent of orders sent",
      "scope": "platform",
      "window_min": 5,
      "statistic": "mean",
      "operator": ">",
      "threshold": 2.0,
      "min_orders": 1,
      "for_windows": 1,
      "session_ct": "08:30-15:00",
      "action": "page"
    }
  ]
}
```

## clock\_audit\_Q1\_2026.csv

[Open the file](inputs/clock_audit_Q1_2026.csv) · CSV table, 75 KB

| ts\_utc | host | sync\_source | offset\_us | root\_delay\_us | status |
|---|---|---|---|---|---|
| 2026-01-02T13:00:10Z | gwa-01 | ptp-gm1 | 15 | 12 | OK |
| 2026-01-02T13:00:17Z | hx-01 | ptp-gm1 | 4 | 14 | OK |
| 2026-01-02T14:00:08Z | gwa-01 | ptp-gm1 | 14 | 14 | OK |
| 2026-01-02T14:00:29Z | hx-01 | ptp-gm1 | 29 | 5 | OK |
| 2026-01-02T15:00:05Z | gwa-01 | ptp-gm1 | -2 | 17 | OK |
| 2026-01-02T15:00:14Z | hx-01 | ptp-gm1 | 21 | 10 | OK |
| 2026-01-02T16:00:30Z | hx-01 | ptp-gm1 | 30 | 17 | OK |
| 2026-01-02T16:00:31Z | gwa-01 | ptp-gm1 | 0 | 6 | OK |
| 2026-01-02T17:00:07Z | hx-01 | ptp-gm1 | -23 | 13 | OK |
| 2026-01-02T17:00:32Z | gwa-01 | ptp-gm1 | 5 | 13 | OK |
| 2026-01-02T18:00:29Z | hx-01 | ptp-gm1 | 35 | 10 | OK |
| 2026-01-02T18:00:38Z | gwa-01 | ptp-gm1 | -23 | 12 | OK |
| 2026-01-02T19:00:19Z | gwa-01 | ptp-gm1 | 11 | 15 | OK |
| 2026-01-02T19:00:26Z | hx-01 | ptp-gm1 | 33 | 17 | OK |
| 2026-01-02T20:00:31Z | hx-01 | ptp-gm1 | 12 | 12 | OK |
| 2026-01-02T20:00:34Z | gwa-01 | ptp-gm1 | 8 | 17 | OK |
| 2026-01-02T21:00:06Z | gwa-01 | ptp-gm1 | -37 | 13 | OK |
| 2026-01-02T21:00:13Z | hx-01 | ptp-gm1 | 2 | 7 | OK |
| 2026-01-02T22:00:31Z | gwa-01 | ptp-gm1 | -23 | 17 | OK |
| 2026-01-02T22:00:34Z | hx-01 | ptp-gm1 | 7 | 7 | OK |
| 2026-01-02T23:00:27Z | gwa-01 | ptp-gm1 | 13 | 11 | OK |
| 2026-01-02T23:00:30Z | hx-01 | ptp-gm1 | 17 | 5 | OK |
| 2026-01-05T13:00:24Z | hx-01 | ptp-gm1 | 6 | 8 | OK |
| 2026-01-05T13:00:38Z | gwa-01 | ptp-gm1 | -27 | 4 | OK |
| 2026-01-05T14:00:15Z | gwa-01 | ptp-gm1 | -5 | 14 | OK |
| 2026-01-05T14:00:39Z | hx-01 | ptp-gm1 | 20 | 14 | OK |
| 2026-01-05T15:00:28Z | gwa-01 | ptp-gm1 | -33 | 17 | OK |
| 2026-01-05T15:00:31Z | hx-01 | ptp-gm1 | 8 | 4 | OK |
| 2026-01-05T16:00:23Z | hx-01 | ptp-gm1 | 45 | 15 | OK |
| 2026-01-05T16:00:27Z | gwa-01 | ptp-gm1 | -32 | 9 | OK |
| 2026-01-05T17:00:07Z | hx-01 | ptp-gm1 | -16 | 7 | OK |
| 2026-01-05T17:00:29Z | gwa-01 | ptp-gm1 | 13 | 13 | OK |
| 2026-01-05T18:00:26Z | hx-01 | ptp-gm1 | 8 | 5 | OK |
| 2026-01-05T18:00:33Z | gwa-01 | ptp-gm1 | -12 | 12 | OK |
| 2026-01-05T19:00:21Z | gwa-01 | ptp-gm1 | 44 | 6 | OK |
| 2026-01-05T19:00:26Z | hx-01 | ptp-gm1 | 11 | 4 | OK |
| 2026-01-05T20:00:17Z | hx-01 | ptp-gm1 | -16 | 7 | OK |
| 2026-01-05T20:00:29Z | gwa-01 | ptp-gm1 | -17 | 6 | OK |
| 2026-01-05T21:00:05Z | gwa-01 | ptp-gm1 | 23 | 7 | OK |
| 2026-01-05T21:00:13Z | hx-01 | ptp-gm1 | 25 | 18 | OK |
| 2026-01-05T22:00:16Z | gwa-01 | ptp-gm1 | -22 | 4 | OK |
| 2026-01-05T22:00:17Z | hx-01 | ptp-gm1 | -21 | 16 | OK |
| 2026-01-05T23:00:06Z | hx-01 | ptp-gm1 | -28 | 15 | OK |
| 2026-01-05T23:00:35Z | gwa-01 | ptp-gm1 | 1 | 8 | OK |
| 2026-01-06T13:00:03Z | gwa-01 | ptp-gm1 | -40 | 10 | OK |
| 2026-01-06T13:00:17Z | hx-01 | ptp-gm1 | 4 | 6 | OK |
| 2026-01-06T14:00:16Z | gwa-01 | ptp-gm1 | 39 | 17 | OK |
| 2026-01-06T14:00:21Z | hx-01 | ptp-gm1 | -20 | 18 | OK |
| 2026-01-06T15:00:11Z | hx-01 | ptp-gm1 | -11 | 8 | OK |
| 2026-01-06T15:00:15Z | gwa-01 | ptp-gm1 | -23 | 9 | OK |
| 2026-01-06T16:00:04Z | gwa-01 | ptp-gm1 | 43 | 15 | OK |
| 2026-01-06T16:00:35Z | hx-01 | ptp-gm1 | -28 | 10 | OK |
| 2026-01-06T17:00:03Z | hx-01 | ptp-gm1 | 13 | 18 | OK |
| 2026-01-06T17:00:06Z | gwa-01 | ptp-gm1 | -13 | 7 | OK |
| 2026-01-06T18:00:16Z | hx-01 | ptp-gm1 | -20 | 17 | OK |
| 2026-01-06T18:00:34Z | gwa-01 | ptp-gm1 | -17 | 4 | OK |
| 2026-01-06T19:00:23Z | hx-01 | ptp-gm1 | 15 | 14 | OK |
| 2026-01-06T19:00:27Z | gwa-01 | ptp-gm1 | -32 | 5 | OK |
| 2026-01-06T20:00:30Z | hx-01 | ptp-gm1 | 14 | 9 | OK |

… (1,624 more rows in the original file)

## dashboard\_export\_Q1\_2026.xlsx

[Open the file](inputs/dashboard_export_Q1_2026.xlsx) · Excel workbook, 11 KB

**Sheet: Monthly**

| Hedge trading platform: operations dashboard |   |   |   |   |   |
|---|---|---|---|---|---|
| Export of published monthly figures, Q1 2026. Exported 2026-04-06 07:12 PT by tsm-dash. |   |   |   |   |   |
| Metric | Measure | Target | Jan 2026 | Feb 2026 | Mar 2026 |
| M1 | Availability, % | &gt;= 99.50 | 99.78 | 100 | 100 |
| M2 | Order acknowledgement p50, ms |   | 58.3 | 55.3 | 49.1 |
| M2 | Order acknowledgement p99, ms | &lt;= 200 | 177.9 | 174.2 | 166.3 |
| M3 | Timeliness, % | &gt;= 99.50 | 99.97 | 99.94 | 99.97 |
| M4 | Internal latency p50, ms |   | 4.58 | 4.71 | 3.99 |
| M4 | Internal latency p99, ms | &lt;= 15 | 12.66 | 12.69 | 12.21 |
| M5 | Refusals, % | &lt;= 0.50 | 0.04 | 0.06 | 1.65 |
| M6 | Schedule completion, % | &gt;= 98.50 | 99.14 | 98.75 | 98.38 |
|   | Trading days |   | 20 | 19 | 22 |
|   | Orders sent |   | 16330 | 15546 | 18295 |

**Sheet: Daily**

| Trade date | Orders sent | M1 availability % | M2 ack p50 ms | M2 ack p99 ms | M3 timeliness % | M4 internal p50 ms | M4 internal p99 ms | M5 refusals % | M6 completion % |
|---|---|---|---|---|---|---|---|---|---|
| 2026-01-02 | 809 | 100 | 58.904 | 200.191 | 100 | 4.569 | 12.131 | 0 | 99.339 |
| 2026-01-05 | 772 | 100 | 58.895 | 172.555 | 100 | 4.591 | 12.186 | 0.13 | 99.364 |
| 2026-01-06 | 797 | 100 | 56.671 | 142.28 | 100 | 4.573 | 12.986 | 0.125 | 98.873 |
| 2026-01-07 | 867 | 100 | 58.514 | 188.891 | 100 | 4.561 | 13.094 | 0 | 99.543 |
| 2026-01-08 | 804 | 100 | 57.678 | 235.916 | 100 | 4.611 | 11.655 | 0 | 99.363 |
| 2026-01-09 | 801 | 100 | 57.239 | 166.45 | 100 | 4.628 | 11.464 | 0 | 99.236 |
| 2026-01-12 | 794 | 100 | 57.499 | 150.311 | 100 | 4.62 | 11.469 | 0 | 98.842 |
| 2026-01-13 | 793 | 100 | 58.721 | 179.403 | 100 | 4.619 | 12.71 | 0.126 | 99.196 |
| 2026-01-14 | 834 | 95.679 | 58.083 | 175.852 | 100 | 4.521 | 13.689 | 0 | 99.368 |
| 2026-01-15 | 770 | 100 | 57.191 | 157.515 | 100 | 4.587 | 15.711 | 0 | 98.997 |
| 2026-01-16 | 840 | 100 | 59.522 | 182.308 | 100 | 4.537 | 12.457 | 0 | 99.469 |
| 2026-01-20 | 841 | 100 | 58.577 | 198.96 | 99.643 | 4.557 | 15.019 | 0 | 98.744 |
| 2026-01-21 | 848 | 100 | 61.381 | 220.181 | 100 | 4.598 | 11.838 | 0.236 | 99.17 |
| 2026-01-22 | 842 | 100 | 57.935 | 146.802 | 100 | 4.645 | 11.412 | 0 | 99.133 |
| 2026-01-23 | 791 | 100 | 58.251 | 185.298 | 100 | 4.506 | 12.118 | 0 | 99.541 |
| 2026-01-26 | 800 | 100 | 58.188 | 182.587 | 99.75 | 4.59 | 12.913 | 0 | 99.306 |
| 2026-01-27 | 871 | 100 | 58.649 | 180.986 | 100 | 4.577 | 12.224 | 0 | 99.451 |
| 2026-01-28 | 825 | 100 | 56.595 | 152.124 | 100 | 4.524 | 11.473 | 0.121 | 98.016 |
| 2026-01-29 | 831 | 100 | 59.223 | 184.908 | 100 | 4.534 | 12.724 | 0 | 98.822 |
| 2026-01-30 | 800 | 100 | 58.163 | 153.583 | 100 | 4.588 | 13.954 | 0 | 99.04 |
| 2026-02-02 | 795 | 100 | 60.564 | 201.15 | 99.874 | 4.592 | 12.347 | 0 | 99.114 |
| 2026-02-03 | 855 | 100 | 58.427 | 164.503 | 99.883 | 4.602 | 12.916 | 0 | 99.06 |
| 2026-02-04 | 837 | 100 | 56.684 | 151.533 | 100 | 4.562 | 12.96 | 0.119 | 99.475 |
| 2026-02-05 | 842 | 100 | 56.903 | 164.865 | 99.881 | 4.53 | 11.807 | 0.119 | 99.515 |
| 2026-02-06 | 806 | 100 | 59.644 | 161.312 | 100 | 4.581 | 11.761 | 0 | 99.083 |
| 2026-02-09 | 807 | 100 | 58.956 | 174.215 | 99.876 | 4.626 | 10.916 | 0 | 98.224 |
| 2026-02-10 | 819 | 100 | 57.903 | 174.57 | 100 | 4.594 | 13.658 | 0.244 | 98.625 |
| 2026-02-11 | 791 | 100 | 60.627 | 187.587 | 99.874 | 4.499 | 11.219 | 0 | 99.465 |
| 2026-02-12 | 842 | 100 | 59.766 | 192.85 | 99.881 | 4.646 | 12.526 | 0 | 98.79 |
| 2026-02-13 | 774 | 100 | 56.808 | 159.469 | 100 | 4.505 | 11.913 | 0 | 99.135 |
| 2026-02-17 | 802 | 100 | 50.1 | 174.175 | 100 | 4.959 | 12.657 | 0 | 99.159 |
| 2026-02-18 | 813 | 100 | 52.477 | 176.9 | 99.877 | 4.801 | 12.683 | 0.123 | 98.373 |
| 2026-02-19 | 809 | 100 | 52.065 | 199.336 | 99.876 | 4.83 | 13.982 | 0 | 99.362 |
| 2026-02-20 | 807 | 100 | 52.541 | 227.001 | 100 | 4.766 | 14.481 | 0 | 98.783 |
| 2026-02-23 | 779 | 100 | 50.496 | 131.821 | 100 | 4.873 | 11.889 | 0 | 99.041 |
| 2026-02-24 | 812 | 100 | 51.614 | 172.079 | 100 | 4.838 | 12.446 | 0.246 | 94.803 |
| 2026-02-25 | 856 | 100 | 50.98 | 173.132 | 100 | 4.904 | 13.786 | 0.234 | 98.328 |
| 2026-02-26 | 827 | 100 | 51.497 | 154.729 | 100 | 4.896 | 14.956 | 0.121 | 98.211 |
| 2026-02-27 | 873 | 100 | 52.591 | 167.63 | 99.885 | 4.83 | 12.122 | 0 | 99.296 |
| 2026-03-02 | 819 | 100 | 52.439 | 152.925 | 100 | 4.167 | 15.206 | 0 | 99.386 |
| 2026-03-03 | 801 | 100 | 50.619 | 146.352 | 100 | 4.05 | 13.007 | 0 | 99.563 |
| 2026-03-04 | 776 | 100 | 52.784 | 171.319 | 100 | 4.061 | 9.684 | 0 | 99.609 |
| 2026-03-05 | 842 | 100 | 52.355 | 175.758 | 100 | 4.119 | 11.735 | 0 | 99.221 |
| 2026-03-06 | 846 | 100 | 51.645 | 151.153 | 100 | 4.111 | 12.117 | 0.118 | 99.342 |
| 2026-03-09 | 810 | 100 | 49.785 | 151.496 | 100 | 3.868 | 11.11 | 0 | 98.877 |
| 2026-03-10 | 832 | 100 | 49.924 | 213.485 | 100 | 3.933 | 12.453 | 0 | 98.888 |
| 2026-03-11 | 840 | 100 | 49.704 | 167.077 | 100 | 3.988 | 12.818 | 0 | 98.678 |
| 2026-03-12 | 814 | 100 | 49.398 | 145.539 | 100 | 3.984 | 10.938 | 0 | 99.143 |
| 2026-03-13 | 823 | 100 | 43.958 | 145.902 | 99.878 | 3.883 | 12.277 | 0 | 99.416 |
| 2026-03-16 | 780 | 100 | 46.151 | 205.559 | 100 | 3.863 | 12.325 | 0.128 | 99.276 |
| 2026-03-17 | 800 | 100 | 44.238 | 155.458 | 99.875 | 3.958 | 12.969 | 0 | 99.185 |
| 2026-03-18 | 827 | 100 | 49.094 | 162.683 | 100 | 3.981 | 12.203 | 0 | 98.624 |
| 2026-03-19 | 1145 | 100 | 47.404 | 177.06 | 100 | 4.223 | 11.494 | 25.677 | 85.932 |
| 2026-03-20 | 780 | 100 | 46.342 | 184.153 | 99.744 | 3.999 | 12.885 | 0 | 98.344 |
| 2026-03-23 | 845 | 100 | 44.96 | 177.582 | 99.763 | 3.891 | 11.305 | 0 | 99.351 |
| 2026-03-24 | 819 | 100 | 48.898 | 164.985 | 100 | 3.971 | 12.511 | 0.366 | 98.509 |
| 2026-03-25 | 861 | 100 | 50.53 | 179.56 | 100 | 3.978 | 12.48 | 0.116 | 98.378 |
| 2026-03-26 | 762 | 100 | 51.08 | 181.136 | 100 | 4.032 | 12.916 | 0 | 99.642 |
| 2026-03-27 | 821 | 100 | 49.473 | 168.614 | 100 | 3.927 | 11.276 | 0 | 99.073 |

… (2 more rows in the original file)

**Sheet: By gateway**

| Pooled 17 Feb to 31 Mar 2026 (GW-B status page) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Gateway | Orders sent | Ack p50 ms | Ack p99 ms | Internal p50 ms | Internal p99 ms | Orders refused |
| GW-A | 13914 | 64.2 | 209.7 | 4.57 | 12.83 | 299 |
| GW-B | 11759 | 42 | 46.3 | 2.88 | 12.43 | 8 |

## exec\_reports\_Q1\_2026.csv.gz

[Open the file](inputs/exec_reports_Q1_2026.csv.gz) · GZ file, 1.0 MB

GZ file (1,038 KB).

## heartbeats\_Q1\_2026.csv

[Open the file](inputs/heartbeats_Q1_2026.csv) · CSV table, 14 KB

| trade\_date | host | session\_open\_utc | session\_close\_utc | beats\_expected | beats\_received | longest\_gap\_s | gap\_start\_utc | gap\_end\_utc |
|---|---|---|---|---|---|---|---|---|
| 2026-01-02 | hx-01 | 2026-01-02T14:30:00Z | 2026-01-02T21:00:00Z | 2340 | 2339 | 20 | 2026-01-02T15:54:40Z | 2026-01-02T15:55:00Z |
| 2026-01-02 | gwa-01 | 2026-01-02T14:30:00Z | 2026-01-02T21:00:00Z | 2340 | 2338 | 30 | 2026-01-02T17:37:40Z | 2026-01-02T17:38:10Z |
| 2026-01-05 | hx-01 | 2026-01-05T14:30:00Z | 2026-01-05T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-01-05 | gwa-01 | 2026-01-05T14:30:00Z | 2026-01-05T21:00:00Z | 2340 | 2338 | 20 | 2026-01-05T17:21:30Z | 2026-01-05T17:21:50Z |
| 2026-01-06 | hx-01 | 2026-01-06T14:30:00Z | 2026-01-06T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-01-06 | gwa-01 | 2026-01-06T14:30:00Z | 2026-01-06T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-01-07 | hx-01 | 2026-01-07T14:30:00Z | 2026-01-07T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-01-07 | gwa-01 | 2026-01-07T14:30:00Z | 2026-01-07T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-01-08 | hx-01 | 2026-01-08T14:30:00Z | 2026-01-08T21:00:00Z | 2340 | 2339 | 20 | 2026-01-08T18:04:10Z | 2026-01-08T18:04:30Z |
| 2026-01-08 | gwa-01 | 2026-01-08T14:30:00Z | 2026-01-08T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-01-09 | hx-01 | 2026-01-09T14:30:00Z | 2026-01-09T21:00:00Z | 2340 | 2338 | 20 | 2026-01-09T18:31:10Z | 2026-01-09T18:31:30Z |
| 2026-01-09 | gwa-01 | 2026-01-09T14:30:00Z | 2026-01-09T21:00:00Z | 2340 | 2338 | 20 | 2026-01-09T19:06:40Z | 2026-01-09T19:07:00Z |
| 2026-01-12 | hx-01 | 2026-01-12T14:30:00Z | 2026-01-12T21:00:00Z | 2340 | 2338 | 30 | 2026-01-12T16:23:20Z | 2026-01-12T16:23:50Z |
| 2026-01-12 | gwa-01 | 2026-01-12T14:30:00Z | 2026-01-12T21:00:00Z | 2340 | 2339 | 20 | 2026-01-12T15:47:20Z | 2026-01-12T15:47:40Z |
| 2026-01-13 | hx-01 | 2026-01-13T14:30:00Z | 2026-01-13T21:00:00Z | 2340 | 2338 | 30 | 2026-01-13T15:58:50Z | 2026-01-13T15:59:20Z |
| 2026-01-13 | gwa-01 | 2026-01-13T14:30:00Z | 2026-01-13T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-01-14 | hx-01 | 2026-01-14T14:30:00Z | 2026-01-14T21:00:00Z | 2340 | 2339 | 20 | 2026-01-14T14:49:40Z | 2026-01-14T14:50:00Z |
| 2026-01-14 | gwa-01 | 2026-01-14T14:30:00Z | 2026-01-14T21:00:00Z | 2340 | 2239 | 1011 | 2026-01-14T16:07:07Z | 2026-01-14T16:23:58Z |
| 2026-01-15 | hx-01 | 2026-01-15T14:30:00Z | 2026-01-15T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-01-15 | gwa-01 | 2026-01-15T14:30:00Z | 2026-01-15T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-01-16 | hx-01 | 2026-01-16T14:30:00Z | 2026-01-16T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-01-16 | gwa-01 | 2026-01-16T14:30:00Z | 2026-01-16T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-01-20 | hx-01 | 2026-01-20T14:30:00Z | 2026-01-20T21:00:00Z | 2340 | 2339 | 20 | 2026-01-20T17:16:50Z | 2026-01-20T17:17:10Z |
| 2026-01-20 | gwa-01 | 2026-01-20T14:30:00Z | 2026-01-20T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-01-21 | hx-01 | 2026-01-21T14:30:00Z | 2026-01-21T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-01-21 | gwa-01 | 2026-01-21T14:30:00Z | 2026-01-21T21:00:00Z | 2340 | 2338 | 30 | 2026-01-21T16:24:50Z | 2026-01-21T16:25:20Z |
| 2026-01-22 | hx-01 | 2026-01-22T14:30:00Z | 2026-01-22T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-01-22 | gwa-01 | 2026-01-22T14:30:00Z | 2026-01-22T21:00:00Z | 2340 | 2339 | 20 | 2026-01-22T20:55:50Z | 2026-01-22T20:56:10Z |
| 2026-01-23 | hx-01 | 2026-01-23T14:30:00Z | 2026-01-23T21:00:00Z | 2340 | 2338 | 20 | 2026-01-23T20:17:50Z | 2026-01-23T20:18:10Z |
| 2026-01-23 | gwa-01 | 2026-01-23T14:30:00Z | 2026-01-23T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-01-26 | hx-01 | 2026-01-26T14:30:00Z | 2026-01-26T21:00:00Z | 2340 | 2339 | 20 | 2026-01-26T18:39:30Z | 2026-01-26T18:39:50Z |
| 2026-01-26 | gwa-01 | 2026-01-26T14:30:00Z | 2026-01-26T21:00:00Z | 2340 | 2338 | 30 | 2026-01-26T20:35:00Z | 2026-01-26T20:35:30Z |
| 2026-01-27 | hx-01 | 2026-01-27T14:30:00Z | 2026-01-27T21:00:00Z | 2340 | 2339 | 20 | 2026-01-27T15:15:20Z | 2026-01-27T15:15:40Z |
| 2026-01-27 | gwa-01 | 2026-01-27T14:30:00Z | 2026-01-27T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-01-28 | hx-01 | 2026-01-28T14:30:00Z | 2026-01-28T21:00:00Z | 2340 | 2338 | 20 | 2026-01-28T19:41:20Z | 2026-01-28T19:41:40Z |
| 2026-01-28 | gwa-01 | 2026-01-28T14:30:00Z | 2026-01-28T21:00:00Z | 2340 | 2339 | 20 | 2026-01-28T16:24:10Z | 2026-01-28T16:24:30Z |
| 2026-01-29 | hx-01 | 2026-01-29T14:30:00Z | 2026-01-29T21:00:00Z | 2340 | 2339 | 20 | 2026-01-29T18:20:20Z | 2026-01-29T18:20:40Z |
| 2026-01-29 | gwa-01 | 2026-01-29T14:30:00Z | 2026-01-29T21:00:00Z | 2340 | 2339 | 20 | 2026-01-29T19:29:00Z | 2026-01-29T19:29:20Z |
| 2026-01-30 | hx-01 | 2026-01-30T14:30:00Z | 2026-01-30T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-01-30 | gwa-01 | 2026-01-30T14:30:00Z | 2026-01-30T21:00:00Z | 2340 | 2339 | 20 | 2026-01-30T14:31:20Z | 2026-01-30T14:31:40Z |
| 2026-02-02 | hx-01 | 2026-02-02T14:30:00Z | 2026-02-02T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-02-02 | gwa-01 | 2026-02-02T14:30:00Z | 2026-02-02T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-02-03 | hx-01 | 2026-02-03T14:30:00Z | 2026-02-03T21:00:00Z | 2340 | 2338 | 20 | 2026-02-03T20:01:40Z | 2026-02-03T20:02:00Z |
| 2026-02-03 | gwa-01 | 2026-02-03T14:30:00Z | 2026-02-03T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-02-04 | hx-01 | 2026-02-04T14:30:00Z | 2026-02-04T21:00:00Z | 2340 | 2339 | 20 | 2026-02-04T17:54:20Z | 2026-02-04T17:54:40Z |
| 2026-02-04 | gwa-01 | 2026-02-04T14:30:00Z | 2026-02-04T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-02-05 | hx-01 | 2026-02-05T14:30:00Z | 2026-02-05T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-02-05 | gwa-01 | 2026-02-05T14:30:00Z | 2026-02-05T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-02-06 | hx-01 | 2026-02-06T14:30:00Z | 2026-02-06T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-02-06 | gwa-01 | 2026-02-06T14:30:00Z | 2026-02-06T21:00:00Z | 2340 | 2340 | 10 |   |   |
| 2026-02-09 | hx-01 | 2026-02-09T14:30:00Z | 2026-02-09T21:00:00Z | 2340 | 2339 | 20 | 2026-02-09T17:29:50Z | 2026-02-09T17:30:10Z |
| 2026-02-09 | gwa-01 | 2026-02-09T14:30:00Z | 2026-02-09T21:00:00Z | 2340 | 2338 | 30 | 2026-02-09T18:28:20Z | 2026-02-09T18:28:50Z |
| 2026-02-10 | hx-01 | 2026-02-10T14:30:00Z | 2026-02-10T21:00:00Z | 2340 | 2338 | 20 | 2026-02-10T19:35:30Z | 2026-02-10T19:35:50Z |
| 2026-02-10 | gwa-01 | 2026-02-10T14:30:00Z | 2026-02-10T21:00:00Z | 2340 | 2338 | 30 | 2026-02-10T18:48:40Z | 2026-02-10T18:49:10Z |
| 2026-02-11 | hx-01 | 2026-02-11T14:30:00Z | 2026-02-11T21:00:00Z | 2340 | 2339 | 20 | 2026-02-11T20:16:10Z | 2026-02-11T20:16:30Z |
| 2026-02-11 | gwa-01 | 2026-02-11T14:30:00Z | 2026-02-11T21:00:00Z | 2340 | 2338 | 20 | 2026-02-11T20:22:20Z | 2026-02-11T20:22:40Z |
| 2026-02-12 | hx-01 | 2026-02-12T14:30:00Z | 2026-02-12T21:00:00Z | 2340 | 2338 | 30 | 2026-02-12T17:36:00Z | 2026-02-12T17:36:30Z |
| 2026-02-12 | gwa-01 | 2026-02-12T14:30:00Z | 2026-02-12T21:00:00Z | 2340 | 2338 | 20 | 2026-02-12T16:57:20Z | 2026-02-12T16:57:40Z |
| 2026-02-13 | hx-01 | 2026-02-13T14:30:00Z | 2026-02-13T21:00:00Z | 2340 | 2338 | 30 | 2026-02-13T16:20:10Z | 2026-02-13T16:20:40Z |

… (94 more rows in the original file)

## incident\_and\_change\_log\_Q1\_2026.xlsx

[Open the file](inputs/incident_and_change_log_Q1_2026.xlsx) · Excel workbook, 7 KB

**Sheet: Incidents**

| Incident | Opened (PT) | Closed (PT) | System | Severity | Summary | Detected by | Status | Owner |
|---|---|---|---|---|---|---|---|---|
| INC-2601 | 2026-01-14 08:07 | 2026-01-14 08:24 | GW-A | 2 | gwa-01 gateway process crashed on a malformed session message. Restarted by hand. All instruments stopped. | Pager PG-01 | Closed | B. Mills |
| INC-2602 | 2026-01-24 09:00 | 2026-01-24 12:40 | All | 4 | Saturday DR drill. Failover to Mount Vernon site took 11 min against 15 min plan. Outside session. | Planned | Closed | T. Thomas |
| INC-2603 | 2026-02-05 10:44 | 2026-02-05 11:25 | GW-A | 2 | ICE session dropped and did not log back on (sequence number reset). MFS only. CME orders unaffected. | Hedging desk call | Closed | K. Kowalski |
| INC-2604 | 2026-02-12 17:30 | 2026-02-12 21:05 | Reporting | 4 | Overnight hedge effectiveness file two hours late to Actuarial. Database job blocked. Outside session. | Actuarial | Closed | B. Mills |
| INC-2605 | 2026-03-02 05:10 | 2026-03-02 06:05 | Network | 3 | Core switch replacement (CHG-0131) ran 25 min past its window. Finished before the open. | Planned | Closed | T. Thomas |
| INC-2606 | 2026-03-19 08:33 | 2026-03-19 09:08 | GW-A | 2 | ES buys refused: net position limit at the FCM had not been reset after the June roll. FCM reset it 09:08. ES held orders then went. | Pager PG-03 | Closed | K. Kowalski |
| INC-2607 | 2026-03-26 12:31 | 2026-03-26 13:00 | GW-B | 3 | Treasury orders slow into the close. FCM confirms a queue building on its order router from 12:31. Cause with FCM, ticket 88-40713. | Hedging desk call | Open | B. Mills |

**Sheet: Changes**

| Change | Date | System | Description | Status | Owner |
|---|---|---|---|---|---|
| CHG-0107 | 2026-01-08 | hx-01 | Hedge engine 7.4.2: log rotation and calendar for 2026. | Done | B. Mills |
| CHG-0119 | 2026-02-17 | GW-B | GW-B live for ZF, ZN, ZB. All Treasury orders move from GW-A at the open. | Done | R. Hall |
| CHG-0124 | 2026-02-26 | hx-01 | Treasury futures roll, H6 to M6. | Done | Hedging desk |
| CHG-0131 | 2026-03-02 | Network | Core switch replacement, pre-open. PTP VLAN not carried to the GW-B rack on the new switch; gwb-01 time source moved to the data-centre NTP pool for now. | Done | T. Thomas |
| CHG-0136 | 2026-03-09 | GW-B | RTY pilot: even-numbered cycles to GW-B, odd-numbered stay on GW-A. | Done | R. Hall |
| CHG-0140 | 2026-03-16 | hx-01 | Equity index futures roll, H6 to M6. | Done | Hedging desk |
| CHG-0152 | 2026-04-18 | Network | Restore PTP VLAN to the GW-B rack. | Scheduled | T. Thomas |

## metrics\_job.sql

[Open the file](inputs/metrics_job.sql) · SQL code, 5 KB

```
-- metrics_job.sql                                   Trading Systems Metrics
-- Nightly job behind the operations dashboard. PostgreSQL 15.
-- Loads: orders, exec_reports, heartbeats (one table per log, same column names)
--
-- v1.0  2023-05-11  K. Kowalski   first version, GW-A only
-- v2.1  2024-02-20  K. Kowalski   completion added, MFS added
-- v3.0  2025-06-03  B. Mills      split by gateway for the GW-B project
-- v3.1  2025-09-18  B. Mills      session-length constant moved to params

CREATE TEMP VIEW params AS
SELECT 390.0 AS session_minutes, 90 AS gap_floor_s;

-- first execution report back on each order = acknowledgement
CREATE TEMP VIEW ack AS
SELECT order_id, MIN(recv_ts_utc) AS ack_ts
FROM   exec_reports
GROUP  BY order_id;

CREATE TEMP VIEW rej AS
SELECT DISTINCT order_id FROM exec_reports WHERE exec_type_150 = '8';

CREATE TEMP VIEW fills AS
SELECT order_id, SUM(last_qty_32) AS filled
FROM   exec_reports WHERE exec_type_150 = 'F'
GROUP  BY order_id;

CREATE TEMP VIEW ord AS
SELECT o.order_id, o.gateway, o.qty,
       (o.decision_ts_utc AT TIME ZONE 'UTC')::date                        AS trade_date,
       EXTRACT(EPOCH FROM (o.gw_out_ts_utc - o.decision_ts_utc)) * 1000.0  AS internal_ms,
       EXTRACT(EPOCH FROM (a.ack_ts - o.gw_out_ts_utc)) * 1000.0           AS ack_ms,
       (r.order_id IS NOT NULL)::int                                       AS refused,
       COALESCE(f.filled, 0)                                               AS filled
FROM   orders o
LEFT   JOIN ack   a USING (order_id)
LEFT   JOIN rej   r USING (order_id)
LEFT   JOIN fills f USING (order_id);

-- ---------------------------------------------------------------- daily
CREATE TEMP TABLE daily AS
SELECT trade_date,
       COUNT(*)                                                            AS orders,
       PERCENTILE_CONT(0.50) WITHIN GROUP (ORDER BY ack_ms)                AS m2_ack_p50_ms,
       PERCENTILE_CONT(0.99) WITHIN GROUP (ORDER BY ack_ms)                AS m2_ack_p99_ms,
       SUM((COALESCE(ack_ms, 1e9) <= 2000)::int)                           AS n_timely,
       PERCENTILE_CONT(0.50) WITHIN GROUP (ORDER BY internal_ms)           AS m4_int_p50_ms,
       PERCENTILE_CONT(0.99) WITHIN GROUP (ORDER BY internal_ms)           AS m4_int_p99_ms,
       SUM(refused)                                                        AS n_refused,
       SUM(filled)                                                         AS qty_filled,
       SUM(qty)                                                            AS qty_sent
FROM   ord
GROUP  BY trade_date;

CREATE TEMP TABLE daily_avail AS
SELECT h.trade_date,
       100.0 * (1 - MAX(CASE WHEN h.longest_gap_s > p.gap_floor_s
                             THEN h.longest_gap_s / 60.0 ELSE 0 END)
                    / MAX(p.session_minutes))                              AS m1_avail_pct
FROM   heartbeats h CROSS JOIN params p
GROUP  BY h.trade_date;

-- -------------------------------------------------------------- monthly
CREATE TEMP TABLE monthly AS
SELECT TO_CHAR(d.trade_date, 'YYYY-MM')                                    AS month,
       COUNT(*)                                                            AS trading_days,
       SUM(d.orders)                                                       AS orders,
       AVG(v.m1_avail_pct)                                                 AS m1_avail_pct,
       AVG(d.m2_ack_p50_ms)                                                AS m2_ack_p50_ms,
       AVG(d.m2_ack_p99_ms)                                                AS m2_ack_p99_ms,
       100.0 * SUM(d.n_timely)   / SUM(d.orders)                           AS m3_timely_pct,
       AVG(d.m4_int_p50_ms)                                                AS m4_int_p50_ms,
       AVG(d.m4_int_p99_ms)                                                AS m4_int_p99_ms,
       100.0 * SUM(d.n_refused)  / SUM(d.orders)                           AS m5_refused_pct,
       100.0 * SUM(d.qty_filled) / SUM(d.qty_sent)                         AS m6_complete_pct
FROM   daily d JOIN daily_avail v USING (trade_date)
GROUP  BY 1;

-- --------------------------------------------------- by gateway, pooled
-- used for the GW-B status page; :from_date = cutover
CREATE TEMP TABLE by_gateway AS
SELECT gateway,
       COUNT(*)                                                            AS orders,
       PERCENTILE_CONT(0.50) WITHIN GROUP (ORDER BY ack_ms)                AS ack_p50_ms,
       PERCENTILE_CONT(0.99) WITHIN GROUP (ORDER BY ack_ms)                AS ack_p99_ms,
       PERCENTILE_CONT(0.50) WITHIN GROUP (ORDER BY internal_ms)           AS int_p50_ms,
       PERCENTILE_CONT(0.99) WITHIN GROUP (ORDER BY internal_ms)           AS int_p99_ms,
       SUM(refused)                                                        AS refused
FROM   ord
WHERE  trade_date >= :'from_date'
GROUP  BY gateway;

SELECT * FROM monthly    ORDER BY month;
SELECT * FROM by_gateway ORDER BY gateway;
```

## orders\_Q1\_2026.csv.gz

[Open the file](inputs/orders_Q1_2026.csv.gz) · GZ file, 900 KB

GZ file (900 KB).

## pages\_Q1\_2026.csv

[Open the file](inputs/pages_Q1_2026.csv) · CSV table, 20 KB

| page\_id | fired\_utc | rule | value | on\_call | ack\_minutes | disposition | incident | note |
|---|---|---|---|---|---|---|---|---|
| PG26-0001 | 2026-01-02T14:35:06Z | PG-02 | 296.3 | K. Kowalski | 2 | No action |   | cleared by itself |
| PG26-0002 | 2026-01-02T14:50:07Z | PG-02 | 238.3 | K. Kowalski | 3 | No action |   |   |
| PG26-0003 | 2026-01-02T20:35:04Z | PG-02 | 167.5 | K. Kowalski | 7 | No action |   | cleared by itself |
| PG26-0004 | 2026-01-02T20:50:04Z | PG-02 | 168.9 | K. Kowalski | 7 | No action |   | cleared by itself |
| PG26-0005 | 2026-01-05T14:35:03Z | PG-02 | 212.6 | T. Thomas | 3 | No action |   |   |
| PG26-0006 | 2026-01-05T14:50:05Z | PG-02 | 374.2 | T. Thomas | 2 | No action |   | usual open |
| PG26-0007 | 2026-01-05T20:15:02Z | PG-03 | 8.3 | T. Thomas | 3 | No action |   | price band, one order |
| PG26-0008 | 2026-01-05T20:35:03Z | PG-02 | 162.8 | T. Thomas | 2 | No action |   | usual close |
| PG26-0009 | 2026-01-06T14:50:03Z | PG-02 | 183.5 | T. Thomas | 5 | No action |   | cleared by itself |
| PG26-0010 | 2026-01-06T19:55:05Z | PG-03 | 8.3 | T. Thomas | 1 | No action |   |   |
| PG26-0011 | 2026-01-06T20:35:06Z | PG-02 | 184.6 | T. Thomas | 3 | No action |   |   |
| PG26-0012 | 2026-01-06T20:50:08Z | PG-02 | 156.3 | T. Thomas | 3 | No action |   |   |
| PG26-0013 | 2026-01-07T14:35:03Z | PG-02 | 181.3 | T. Thomas | 8 | No action |   | cleared by itself |
| PG26-0014 | 2026-01-07T14:50:05Z | PG-02 | 156.0 | T. Thomas | 3 | No action |   | usual open |
| PG26-0015 | 2026-01-07T20:35:07Z | PG-02 | 236.7 | T. Thomas | 9 | No action |   | usual close |
| PG26-0016 | 2026-01-07T20:50:05Z | PG-02 | 226.4 | T. Thomas | 1 | No action |   | close |
| PG26-0017 | 2026-01-08T14:35:03Z | PG-02 | 222.3 | T. Thomas | 2 | No action |   | cleared by itself |
| PG26-0018 | 2026-01-08T14:50:05Z | PG-02 | 176.2 | T. Thomas | 3 | No action |   | cleared by itself |
| PG26-0019 | 2026-01-08T20:35:02Z | PG-02 | 256.5 | T. Thomas | 2 | No action |   | close |
| PG26-0020 | 2026-01-08T20:50:05Z | PG-02 | 266.2 | T. Thomas | 9 | No action |   | close |
| PG26-0021 | 2026-01-09T14:40:03Z | PG-02 | 187.8 | T. Thomas | 3 | No action |   | open |
| PG26-0022 | 2026-01-09T14:55:05Z | PG-02 | 163.0 | T. Thomas | 7 | No action |   | cleared by itself |
| PG26-0023 | 2026-01-09T20:45:07Z | PG-02 | 353.0 | T. Thomas | 1 | No action |   | cleared by itself |
| PG26-0024 | 2026-01-12T14:40:03Z | PG-02 | 172.6 | B. Mills | 4 | No action |   |   |
| PG26-0025 | 2026-01-12T20:40:02Z | PG-02 | 208.7 | B. Mills | 7 | No action |   | close |
| PG26-0026 | 2026-01-12T20:55:04Z | PG-02 | 234.4 | B. Mills | 8 | No action |   | cleared by itself |
| PG26-0027 | 2026-01-13T14:35:07Z | PG-02 | 260.4 | B. Mills | 3 | No action |   | usual open |
| PG26-0028 | 2026-01-13T14:55:08Z | PG-02 | 204.0 | B. Mills | 11 | No action |   | usual open |
| PG26-0029 | 2026-01-13T16:05:02Z | PG-03 | 7.1 | B. Mills | 6 | No action |   |   |
| PG26-0030 | 2026-01-13T20:35:05Z | PG-02 | 246.2 | B. Mills | 3 | No action |   |   |
| PG26-0031 | 2026-01-13T20:50:02Z | PG-02 | 225.3 | B. Mills | 3 | No action |   | close |
| PG26-0032 | 2026-01-14T14:35:06Z | PG-02 | 236.7 | B. Mills | 3 | No action |   |   |
| PG26-0033 | 2026-01-14T14:50:08Z | PG-02 | 189.1 | B. Mills | 9 | No action |   | cleared by itself |
| PG26-0034 | 2026-01-14T16:08:38Z | PG-01 | 95.0 | B. Mills | 1 | Actioned | INC-2601 | gwa-01 process down, restarted |
| PG26-0035 | 2026-01-14T20:35:08Z | PG-02 | 180.6 | B. Mills | 4 | No action |   | close |
| PG26-0036 | 2026-01-14T20:50:04Z | PG-02 | 156.3 | B. Mills | 4 | No action |   |   |
| PG26-0037 | 2026-01-15T14:45:05Z | PG-02 | 193.1 | B. Mills | 3 | No action |   | open |
| PG26-0038 | 2026-01-15T15:00:06Z | PG-02 | 150.7 | B. Mills | 3 | No action |   |   |
| PG26-0039 | 2026-01-15T20:35:08Z | PG-02 | 305.5 | B. Mills | 7 | No action |   |   |
| PG26-0040 | 2026-01-15T20:50:08Z | PG-02 | 153.4 | B. Mills | 2 | No action |   | usual close |
| PG26-0041 | 2026-01-16T14:35:07Z | PG-02 | 162.2 | B. Mills | 3 | No action |   | open |
| PG26-0042 | 2026-01-16T14:50:04Z | PG-02 | 190.5 | B. Mills | 2 | No action |   |   |
| PG26-0043 | 2026-01-16T20:35:03Z | PG-02 | 248.7 | B. Mills | 6 | No action |   | close |
| PG26-0044 | 2026-01-16T20:50:05Z | PG-02 | 166.9 | B. Mills | 8 | No action |   | close |
| PG26-0045 | 2026-01-20T14:35:06Z | PG-02 | 290.0 | K. Kowalski | 1 | No action |   | cleared by itself |
| PG26-0046 | 2026-01-20T14:50:06Z | PG-02 | 157.3 | K. Kowalski | 6 | No action |   | usual open |
| PG26-0047 | 2026-01-20T15:40:08Z | PG-02 | 177.2 | K. Kowalski | 6 | No action |   | cleared by itself |
| PG26-0048 | 2026-01-20T19:20:07Z | PG-02 | 5210.9 | K. Kowalski | 1 | No action |   | one slow order |
| PG26-0049 | 2026-01-20T20:35:04Z | PG-02 | 251.3 | K. Kowalski | 1 | No action |   | usual close |
| PG26-0050 | 2026-01-20T20:50:05Z | PG-02 | 203.5 | K. Kowalski | 5 | No action |   |   |
| PG26-0051 | 2026-01-21T14:35:05Z | PG-02 | 329.7 | K. Kowalski | 1 | No action |   |   |
| PG26-0052 | 2026-01-21T14:50:06Z | PG-02 | 333.1 | K. Kowalski | 4 | No action |   | open |
| PG26-0053 | 2026-01-21T16:05:04Z | PG-03 | 7.1 | K. Kowalski | 2 | No action |   | price band, one order |
| PG26-0054 | 2026-01-21T18:15:02Z | PG-03 | 14.3 | K. Kowalski | 7 | No action |   | one order |
| PG26-0055 | 2026-01-21T20:35:02Z | PG-02 | 242.6 | K. Kowalski | 1 | No action |   |   |
| PG26-0056 | 2026-01-21T20:50:05Z | PG-02 | 300.2 | K. Kowalski | 4 | No action |   | cleared by itself |
| PG26-0057 | 2026-01-22T14:35:04Z | PG-02 | 197.8 | K. Kowalski | 2 | No action |   | cleared by itself |
| PG26-0058 | 2026-01-22T20:35:06Z | PG-02 | 167.0 | K. Kowalski | 8 | No action |   | close |
| PG26-0059 | 2026-01-22T20:50:05Z | PG-02 | 410.4 | K. Kowalski | 12 | No action |   | cleared by itself |

… (208 more rows in the original file)

## parent\_schedule\_Q1\_2026.csv

[Open the file](inputs/parent_schedule_Q1_2026.csv) · CSV table, 359 KB

| parent\_id | trade\_date | cycle | instrument | contract | side | parent\_qty | slices | first\_due\_utc | interval\_s | gateway |
|---|---|---|---|---|---|---|---|---|---|---|
| P0102-01-ES | 2026-01-02 | 1 | ES | ESH6 | B | 98 | 14 | 2026-01-02T14:30:14Z | 128 | GW-A |
| P0102-01-NQ | 2026-01-02 | 1 | NQ | NQH6 | B | 39 | 13 | 2026-01-02T14:30:03Z | 138 | GW-A |
| P0102-01-RTY | 2026-01-02 | 1 | RTY | RTYH6 | B | 91 | 13 | 2026-01-02T14:30:01Z | 138 | GW-A |
| P0102-01-ZF | 2026-01-02 | 1 | ZF | ZFH6 | B | 120 | 15 | 2026-01-02T14:30:00Z | 120 | GW-A |
| P0102-01-ZN | 2026-01-02 | 1 | ZN | ZNH6 | B | 104 | 13 | 2026-01-02T14:30:12Z | 138 | GW-A |
| P0102-01-ZB | 2026-01-02 | 1 | ZB | ZBH6 | S | 52 | 13 | 2026-01-02T14:30:09Z | 138 | GW-A |
| P0102-01-MFS | 2026-01-02 | 1 | MFS | MFSH6 | B | 60 | 15 | 2026-01-02T14:30:04Z | 120 | GW-A |
| P0102-02-ES | 2026-01-02 | 2 | ES | ESH6 | B | 110 | 11 | 2026-01-02T15:00:10Z | 163 | GW-A |
| P0102-02-NQ | 2026-01-02 | 2 | NQ | NQH6 | S | 33 | 11 | 2026-01-02T15:00:05Z | 163 | GW-A |
| P0102-02-RTY | 2026-01-02 | 2 | RTY | RTYH6 | B | 72 | 9 | 2026-01-02T15:00:06Z | 200 | GW-A |
| P0102-02-ZF | 2026-01-02 | 2 | ZF | ZFH6 | B | 132 | 11 | 2026-01-02T15:00:18Z | 163 | GW-A |
| P0102-02-ZN | 2026-01-02 | 2 | ZN | ZNH6 | S | 121 | 11 | 2026-01-02T15:00:05Z | 163 | GW-A |
| P0102-02-MFS | 2026-01-02 | 2 | MFS | MFSH6 | B | 36 | 9 | 2026-01-02T15:00:04Z | 200 | GW-A |
| P0102-03-ES | 2026-01-02 | 3 | ES | ESH6 | B | 40 | 8 | 2026-01-02T15:30:07Z | 225 | GW-A |
| P0102-03-NQ | 2026-01-02 | 3 | NQ | NQH6 | S | 40 | 8 | 2026-01-02T15:30:05Z | 225 | GW-A |
| P0102-03-RTY | 2026-01-02 | 3 | RTY | RTYH6 | B | 40 | 10 | 2026-01-02T15:30:17Z | 180 | GW-A |
| P0102-03-ZF | 2026-01-02 | 3 | ZF | ZFH6 | B | 70 | 10 | 2026-01-02T15:30:11Z | 180 | GW-A |
| P0102-03-ZN | 2026-01-02 | 3 | ZN | ZNH6 | S | 88 | 8 | 2026-01-02T15:30:14Z | 225 | GW-A |
| P0102-03-ZB | 2026-01-02 | 3 | ZB | ZBH6 | S | 50 | 10 | 2026-01-02T15:30:14Z | 180 | GW-A |
| P0102-03-MFS | 2026-01-02 | 3 | MFS | MFSH6 | B | 54 | 9 | 2026-01-02T15:30:10Z | 200 | GW-A |
| P0102-04-NQ | 2026-01-02 | 4 | NQ | NQH6 | S | 32 | 8 | 2026-01-02T16:00:10Z | 225 | GW-A |
| P0102-04-RTY | 2026-01-02 | 4 | RTY | RTYH6 | B | 45 | 9 | 2026-01-02T16:00:00Z | 200 | GW-A |
| P0102-04-ZF | 2026-01-02 | 4 | ZF | ZFH6 | B | 90 | 10 | 2026-01-02T16:00:03Z | 180 | GW-A |
| P0102-04-ZN | 2026-01-02 | 4 | ZN | ZNH6 | S | 340 | 10 | 2026-01-02T16:00:15Z | 180 | GW-A |
| P0102-04-ZB | 2026-01-02 | 4 | ZB | ZBH6 | B | 70 | 10 | 2026-01-02T16:00:16Z | 180 | GW-A |
| P0102-04-MFS | 2026-01-02 | 4 | MFS | MFSH6 | B | 48 | 8 | 2026-01-02T16:00:09Z | 225 | GW-A |
| P0102-05-ES | 2026-01-02 | 5 | ES | ESH6 | S | 50 | 10 | 2026-01-02T16:30:07Z | 180 | GW-A |
| P0102-05-NQ | 2026-01-02 | 5 | NQ | NQH6 | S | 50 | 10 | 2026-01-02T16:30:02Z | 180 | GW-A |
| P0102-05-RTY | 2026-01-02 | 5 | RTY | RTYH6 | B | 90 | 9 | 2026-01-02T16:30:03Z | 200 | GW-A |
| P0102-05-ZF | 2026-01-02 | 5 | ZF | ZFH6 | B | 190 | 10 | 2026-01-02T16:30:18Z | 180 | GW-A |
| P0102-05-ZN | 2026-01-02 | 5 | ZN | ZNH6 | B | 110 | 10 | 2026-01-02T16:30:09Z | 180 | GW-A |
| P0102-05-ZB | 2026-01-02 | 5 | ZB | ZBH6 | B | 48 | 8 | 2026-01-02T16:30:03Z | 225 | GW-A |
| P0102-06-ES | 2026-01-02 | 6 | ES | ESH6 | S | 21 | 7 | 2026-01-02T17:00:13Z | 257 | GW-A |
| P0102-06-NQ | 2026-01-02 | 6 | NQ | NQH6 | S | 63 | 9 | 2026-01-02T17:00:11Z | 200 | GW-A |
| P0102-06-RTY | 2026-01-02 | 6 | RTY | RTYH6 | B | 35 | 7 | 2026-01-02T17:00:14Z | 257 | GW-A |
| P0102-06-ZF | 2026-01-02 | 6 | ZF | ZFH6 | B | 48 | 8 | 2026-01-02T17:00:14Z | 225 | GW-A |
| P0102-06-ZN | 2026-01-02 | 6 | ZN | ZNH6 | B | 144 | 9 | 2026-01-02T17:00:13Z | 200 | GW-A |
| P0102-06-ZB | 2026-01-02 | 6 | ZB | ZBH6 | B | 40 | 8 | 2026-01-02T17:00:16Z | 225 | GW-A |
| P0102-06-MFS | 2026-01-02 | 6 | MFS | MFSH6 | B | 63 | 7 | 2026-01-02T17:00:16Z | 257 | GW-A |
| P0102-07-ES | 2026-01-02 | 7 | ES | ESH6 | S | 64 | 8 | 2026-01-02T17:30:03Z | 225 | GW-A |
| P0102-07-RTY | 2026-01-02 | 7 | RTY | RTYH6 | B | 72 | 9 | 2026-01-02T17:30:00Z | 200 | GW-A |
| P0102-07-ZF | 2026-01-02 | 7 | ZF | ZFH6 | B | 98 | 7 | 2026-01-02T17:30:04Z | 257 | GW-A |
| P0102-07-ZN | 2026-01-02 | 7 | ZN | ZNH6 | B | 119 | 7 | 2026-01-02T17:30:04Z | 257 | GW-A |
| P0102-07-ZB | 2026-01-02 | 7 | ZB | ZBH6 | B | 42 | 7 | 2026-01-02T17:30:18Z | 257 | GW-A |
| P0102-07-MFS | 2026-01-02 | 7 | MFS | MFSH6 | S | 32 | 8 | 2026-01-02T17:30:01Z | 225 | GW-A |
| P0102-08-ES | 2026-01-02 | 8 | ES | ESH6 | B | 48 | 8 | 2026-01-02T18:00:00Z | 225 | GW-A |
| P0102-08-NQ | 2026-01-02 | 8 | NQ | NQH6 | B | 28 | 7 | 2026-01-02T18:00:09Z | 257 | GW-A |
| P0102-08-RTY | 2026-01-02 | 8 | RTY | RTYH6 | S | 40 | 8 | 2026-01-02T18:00:11Z | 225 | GW-A |
| P0102-08-ZF | 2026-01-02 | 8 | ZF | ZFH6 | S | 72 | 9 | 2026-01-02T18:00:12Z | 200 | GW-A |
| P0102-08-ZB | 2026-01-02 | 8 | ZB | ZBH6 | B | 49 | 7 | 2026-01-02T18:00:08Z | 257 | GW-A |
| P0102-08-MFS | 2026-01-02 | 8 | MFS | MFSH6 | S | 63 | 9 | 2026-01-02T18:00:04Z | 200 | GW-A |
| P0102-09-ES | 2026-01-02 | 9 | ES | ESH6 | B | 48 | 8 | 2026-01-02T18:30:02Z | 225 | GW-A |
| P0102-09-RTY | 2026-01-02 | 9 | RTY | RTYH6 | S | 40 | 10 | 2026-01-02T18:30:10Z | 180 | GW-A |
| P0102-09-ZF | 2026-01-02 | 9 | ZF | ZFH6 | S | 136 | 8 | 2026-01-02T18:30:03Z | 225 | GW-A |
| P0102-09-ZN | 2026-01-02 | 9 | ZN | ZNH6 | B | 128 | 8 | 2026-01-02T18:30:16Z | 225 | GW-A |
| P0102-09-ZB | 2026-01-02 | 9 | ZB | ZBH6 | S | 50 | 10 | 2026-01-02T18:30:02Z | 180 | GW-A |
| P0102-09-MFS | 2026-01-02 | 9 | MFS | MFSH6 | S | 45 | 9 | 2026-01-02T18:30:09Z | 200 | GW-A |
| P0102-10-NQ | 2026-01-02 | 10 | NQ | NQH6 | B | 45 | 9 | 2026-01-02T19:00:15Z | 200 | GW-A |
| P0102-10-RTY | 2026-01-02 | 10 | RTY | RTYH6 | B | 50 | 10 | 2026-01-02T19:00:10Z | 180 | GW-A |

… (5,055 more rows in the original file)
