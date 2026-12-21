# Trade Portal

trade.claverickcasting.com. Designers and stores upload a model, get a casting price, pay a
deposit and follow the job. Live since March 2025, about 45 orders a week.

Last touched 2026-12-09, DR

## What runs where

| Name on diagrams | What it is | Where |
|---|---|---|
| Browser | React app, `apps/web`. Includes Stripe.js | customer's machine |
| Portal API | Express, `apps/api` | VPS |
| Postgres | portal database | VPS |
| Queue | BullMQ on Redis, one queue called `portal` | VPS |
| Worker | Node process, `apps/worker` | VPS |
| S3 | customers' model files, private bucket | AWS |
| Spot feed | gold and silver price, one GET | outside service |
| Stripe | cards. Deposit at approval, balance after weigh-up | outside service |
| BenchTrack | shop-floor job system, v7, REST | shop server, over the site VPN |
| Email | Postmark, one API call per message | outside service |

The customer and the desk (desk@claverickcasting.com, Vernon and Dakota) are people, not systems.

## Queue jobs

| Job | Put there by | Does | Tries |
|---|---|---|---|
| `send-link` | API, sign-in | emails the sign-in link | 3 |
| `check-file` | API, upload complete or reprice | checks the mesh, prices it | 3, 10 s apart |
| `push-job` | API, Stripe webhook (deposit) | creates the job in BenchTrack | 6, doubling from 30 s |
| `release-job` | API, Stripe webhook (balance) | takes the payment hold off in BenchTrack | 6, doubling from 30 s |
| `sync-jobs` | scheduler | asks BenchTrack what changed | every 10 min, 1 try |

## Quote status

`checking` > `ready` > `approved`, or `checking` > `needs_review`

A `needs_review` quote is priced by hand in the admin screens. A quote holds its metal price for
4 hours from when it was priced.

## Order status

| Status | Means |
|---|---|
| `awaiting_deposit` | approved, card not through yet |
| `deposit_paid` | Stripe confirmed, not in BenchTrack yet |
| `in_production` | has a BenchTrack job number |
| `charging_balance` | weighed, charging the saved card |
| `balance_due` | card declined, customer has a pay link |
| `balance_paid` | Stripe confirmed, job still on hold in BenchTrack |
| `released` | hold off, OK to ship |
| `shipped` | has tracking |
| `needs_attention` | a BenchTrack call gave up, desk finishes it by hand |
| `on_hold` | old, 2025 orders only. Nothing sets it now |

## Small helpers (not much to see)

- `lib/db` Postgres pool. `one`, `oneOrNone`, `query`, `tx`
- `lib/email` `sendEmail(template, to, data)`. Posts to Postmark, logs a failure and carries on, never throws
- `lib/spotFeed` `getSpot()`. One GET, 4 s timeout, throws if it doesn't get a price
- `lib/mesh` measures volume, walls, holes. Runs in the worker, no outside calls
- `lib/pricing` arithmetic only

## Diagrams

| No. | Title | |
|---|---|---|
| SEQ-01 | Sign-in | v1.1, 2026-03-18 |
| SEQ-02 | Upload and quote | to do |
| SEQ-03 | Approve and deposit | to do |
| SEQ-04 | Weigh-up, balance and ship | to do |
