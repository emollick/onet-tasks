# Switchback 4 runbook

Owner: Tyrone Torres, Infrastructure. Last edited 3 Feb 2026.

## What runs where

- Two application servers, `nisb-app1` and `nisb-app2`, in the Neville Island server room. One is live and one is cold standby. The service address moves with the live one.
- PostgreSQL primary `nisb-db1` and a streaming replica `nisb-db2`. The replica usually lags by less than a second. Reports read from it.
- All four jobs run in the same process on the live server: divert replies, handheld confirms, order acknowledgment and wave planning. Divert replies and wave planning draw on the same pool of database connections.

## Divert exchange log

One row per question from the Line 2 PLC. Virginia Alexander pulls the PLC side from the exchange history; a script joins it to our side on sequence and tote.

| Column | Meaning | Clock |
|---|---|---|
| `seq` | Row number in this extract | |
| `tote`, `tunnel` | Tote and scan tunnel | |
| `plc_tx` | Request left the PLC port | PLC |
| `svc_in` | A Switchback worker took the request off the queue | Server |
| `svc_out` | Switchback handed its answer to the network | Server |
| `plc_rx` | Answer reached the PLC port. Blank if the timer had run out | PLC |
| `answer` | What Switchback answered | |
| `exch` | 0 good, 7 reply timer ran out | PLC |

Times are Eastern, to the millisecond. The servers keep time by NTP. The PLC clock is set by hand at the panel and runs free. The extract for the night of 5 January was pulled because that was the busiest night we have had.

The ops board panel "Divert reply time" is `svc_out` minus `svc_in`.

## Order chain, mailbox to acknowledgment

| Step | Runs on | Timing |
|---|---|---|
| 1. Pick up 850s from the mailbox | EDI provider's mailbox, our poller | Every 5 minutes |
| 2. Translate | EDI translator | 20 s or less |
| 3. Credit, license and item checks | ERP batch job | Every 3 minutes; a pass takes 25 s or less |
| 4. Allocate stock and write the 855 | Switchback | Last measured at 35 s for 99% of orders, January |
| 5. Send the 855 | Translator and provider | 15 s or less |

Steps 1 and 3 run on their own schedules and are not tied to each other. Both intervals are set by others: the provider will not poll faster on our plan, and the ERP team will not shorten theirs before the fall upgrade.

## Availability of what we lean on

| Service | Figure | Source |
|---|---|---|
| EDI provider mailbox and network | 99.8% a month | Provider contract |
| ERP, unscheduled outages only | 99.85% a month | Our records, calendar 2025 |
| Switchback, unscheduled outages only | 99.93% a month | Our records, calendar 2025 |

There is no second path for orders if any of the three is down.

## Nightly jobs

| Time | Job | Notes |
|---|---|---|
| 20:40 | Wave 1 planning | Starts once cut-off orders are acknowledged. About 11 minutes on 5 January |
| 22:30 | Wave 2 planning | 4 to 5 minutes |
| 23:15 | Database backup, `nisb-db1` | About 20 minutes. Night shift puts the slow spells down to this |
| 00:00 | Wave 3 planning | 4 to 5 minutes |
| 02:30 | Archive and purge | |

SWB-1182: read wave planning from the replica with its own connections. Raised in October to make planning finish sooner. Estimated at eight working days. Not scheduled.

## Handhelds

Confirms are timed on the handheld, from trigger to screen. January: average 0.31 s, 95th percentile 0.74 s, 99th percentile 1.9 s.

## Patching

Servers are patched and restarted on the second Tuesday of the month at 21:30. About 12 minutes. It is the time when somebody from Infrastructure is still on site.

## Failover

By hand. The PLC stops the line, night shift phones the on-call engineer, the on-call engineer logs in, moves the service address and starts Switchback on the standby.

| Date | What happened | First missed reply to Switchback answering again |
|---|---|---|
| 11 Mar 2025, 22:52 | `nisb-app1` power supply | 14 min |
| 8 Jul 2025, 23:20 | Process ran out of memory | 9 min |
| 24 Sep 2025, 21:47 | Network switch restart | 22 min |
| 2 Dec 2025, 00:11 | Process hung, killed by hand | 11 min |
