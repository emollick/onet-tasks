# YardTicket: what the application calls in the database

Tunde Jones, 9 Sept 2026. The stations, portal and office screens are already built against
these names, arguments and columns. Please keep them. Anything behind them is yours.

## Stations (login `station_app`)

`yt.post_ticket(p jsonb) returns jsonb`

```json
{
  "client_ref": "7c1e0a52-93d8-4f0b-8a6e-2b5f61d7c904",
  "attempt": 2,
  "sent_at": "2026-09-09T10:31:52-04:00",
  "app_version": "3.4.2",
  "queue_depth": 14,
  "yard": "MIL",
  "ticket_no": "03188",
  "scaled_at": "2026-09-09T10:07:00-04:00",
  "station": "MIL-2",
  "scaler": "SC-07",
  "contract_no": "C-26-014",
  "trucker_no": 1052,
  "logs": [
    {"log_no": 1, "species": "WP", "product": "SAW", "length_ft": 16, "dia_in": 14,
     "gross_bf": 135, "defect_bf": 10, "net_bf": 125}
  ]
}
```

Returns `{"status": ..., "ticket_id": ..., "message": ...}`. `status` is one of:

| status | what the station does |
|---|---|
| `accepted` | drops it from the queue |
| `held` | drops it from the queue, shows `message` to the scaler |
| `duplicate` | drops it from the queue, says nothing |
| `review` | drops it from the queue, tells the scaler the office will call. `ticket_id` may be null |

The queue is strictly first in, first out. If the call raises an error, or there is no answer in
10 seconds, the station sends the same ticket again and keeps doing so until it gets one of the
four answers. Nothing behind it moves. `attempt`, `sent_at` and `queue_depth` are filled in fresh on each send.

## Office (login `office_app`)

| call | returns |
|---|---|
| `yt.void_ticket(p_ticket_id bigint, p_reason text, p_by text)` | void |
| `yt.close_week(p_week_ending date, p_by text)` | integer, number of statements made. 0 if that week is already closed. Error if the date is not a Saturday |
| `office.waiting_tickets` | `yard, ticket_no, scaled_at, contract_no, reason`. Everything received that will not be paid until somebody does something |
| `office.statements` | `statement_no, week_ending, payee_no, amount` |
| `office.statement_lines` | `statement_no, week_ending, payee_no, pay_role, ticket_id, lot_no, species, product, net_bf, rate, amount` |

The Close button has no guard on it. People do click twice.

## Portal (login `portal_app`)

`yt.set_viewer(p_party_no integer) returns void`, then any of:

| view | columns |
|---|---|
| `portal.my_tickets` | `ticket_id, yard, season, ticket_no, scaled_at, lot_no, contract_no, trucker_no, net_bf, status` (`accepted`, `held` or `void`) |
| `portal.my_statement_lines` | same columns as `office.statement_lines` |
| `portal.my_lot_volume` | `lot_no, season, species, product, net_bf, loads`. Leaves out void tickets |

How the portal uses it: each page request takes a connection from the pool, runs
`select yt.set_viewer(:party_no)` as its first statement, runs the page's queries (usually two or
three), and gives the connection back. The data layer runs with autocommit on. There is one place
in the code where this happens, so if it has to change it is a small job, but I need to know by 25 September.

## Not built yet

Contract amendments, releasing held loads and clearing the review list are phase 2 screens.
