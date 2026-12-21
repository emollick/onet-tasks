# HaulerLink 2.4 deployment notes

Miguel Harvey, updated 10/09/2026 for 2.4.0-rc2

## What it is

Customer web portal for scale tickets. Our customers are quarries, landfills and
scrap yards. Each one is an *account* with one or more scale houses (*sites*).
The agent on the scale house PC uploads tickets and truck photos. Customers log
in to look up, print, void and export tickets, and mark them billed.

Right now: 22 accounts, 31 sites, 143 customer logins, 4 support logins. About 2,600 tickets
a day in season.

One account must never see another account's tickets. Several of them bid
against each other, and tonnage by hauler is what they care about most.

## Roles

| Role | Who | Can do |
|---|---|---|
| viewer | customer office staff, some haulers | search, view, print, export for own account |
| manager | customer's office manager | same, plus void, mark billed, manage own users, set the webhook |
| support | our help desk (Keisha's group) | view and void for all accounts |

Support logins are only ever created by us, on the server.

## New since 2.3.6

- Managers add and edit their own users (`auth.py`)
- Ticket PDF from the server instead of the scale house reprint (`tickets.py`)
- Webhooks: new tickets pushed to the customer's own system (`sync.py`). Nine
  accounts have asked for it. Four of those have self-signed certificates.
- Sortable columns in the ticket grid (`tickets.py`). The grid offers weighed
  date, ticket no., truck, hauler, material, net weight, status and site name.

## Where it runs

- One Ubuntu 24.04 VM in the Johnstown office rack, on the server VLAN, published to the
  internet at https://tickets.stonycreekscale.com
- nginx on 443 terminates TLS (port 80 only redirects) and passes everything to gunicorn on
  127.0.0.1:8000. The firewall lets in 80 and 443 and nothing else.
- gunicorn runs `app:create_app()` as user `haulerlink`, 4 workers. `app.py` is never run directly
  on the server.
- nginx limits `/auth/` to 20 requests a minute per IP address
- The front end is static files served by nginx from the same host name. It only calls this API.

| Item | Path or address | Notes |
|---|---|---|
| Database | `/var/lib/haulerlink/haulerlink.db` | SQLite, owned by `haulerlink`, mode 0600 |
| Photos | `/var/lib/haulerlink/photos/<ticket id>/` | `front.jpg`, `rear.jpg`, `plate.jpg` |
| Settings | `/etc/haulerlink/haulerlink.env` | session key etc., root:haulerlink, mode 0640 |
| Support console | `http://127.0.0.1:8091` | separate program, no login of its own. Help desk reaches it through an SSH tunnel. `/accounts`, `/users` and `/sites` are plain GET pages. `/sites` shows the site keys for setting up agents. |
| Webhook sender | `haulerlink-webhooks.timer` | small wrapper script calls `flush_webhooks()` every minute |

## Scale house agents

- Agents post to `/sync/v1/tickets` from the customer's own internet connection. Most have no
  fixed IP address.
- Every upload carries the site code. It is also printed at the top of each ticket
  (for example `RICHLAND-2`), followed by the ticket number.
- Agents from 3.0 up sign each upload with the site key. The last site on a 2.x agent was
  upgraded 08/14/2026, all 31 are on 3.2 now.
- 19 of the sites have an unattended kiosk where the driver types in his own name, hauler and
  truck number.

## Release

2.4.0 is planned for Thursday 10/22/2026 after 6 pm. Rollback is the 2.3.6 package and the
database copy taken just before the upgrade.
