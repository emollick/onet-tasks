# DockTime booking service, notes for design

Tariq Esposito, updated 2026-10-19

The service is being rebuilt, so the prototype doesn't talk to it. Use the board export and fake the calls. This is how the real one will behave.

## Board export

`depere-board-2026-10-30.csv` is the staging copy. It is a real busy stretch moved onto Fri Oct 30 to Wed Nov 4 and it ends Wed 6:00 AM site time.

- All times are UTC. De Pere is `America/Chicago`.
- `CONFIRMED` and `BLOCKED` rows take the position for the whole span. `CANCELLED` rows are free again.
- `qty` is pallets, or cases when the load is floor loaded.
- A start is bookable when at least one suitable position is free the whole time and the crew count allows one more. Rules are in Hector's workbook.
- The service picks the position. The carrier finds out which door at the gate.

## Calls

| Call | What it does |
|---|---|
| `POST /holds` | Puts a start aside for this user. Lasts 300 seconds. |
| `PUT /holds/{id}` | Starts the 300 seconds again. Works up to 12 times per hold. |
| `DELETE /holds/{id}` | Lets it go. |
| `POST /appointments` | Turns a hold into an appointment. |
| `PATCH /appointments/{id}` | Edits details. Not the time. |
| `DELETE /appointments/{id}` | Cancels. The slot is open to everyone right away. |
| `POST /late-requests` | Sends a start after the window to the carrier desk. Returns `pending`. |

A lapsed hold returns `410`. Someone else may have the start by then.

## POST /appointments

| Field | Required | |
|---|---|---|
| `load_ref` | yes | zone, pallets, window and account come from this |
| `hold_id` | yes | |
| `contact_phone` | yes | for texts. On file for most accounts. |
| `mode` | yes | `live` or `drop` |
| `legs` | no | two starts, for a two-stop |
| `trailer_no` | no | gate needs it at check-in, can be PATCHed |
| `seal_no` | no | same |
| `replaces` | no | an existing `appointment_id`. Old one is cancelled only if the new one goes through. |

One load can have one active appointment. To move one, today's site calls DELETE, then sends the user back to search.

## Visits export

`depere-yard-visits-q3-2026.csv` is every De Pere inbound visit July to September, times in site time. `gate_in` is when the truck checked in, early or not. `door_start` and `door_end` are the unload. Drops have no door times.

## Search log

`docktime-search-log-2026-09.csv` is everything through DockTime in September, site time. `results` is whether that exact start and mode was open. The carrier desk uses the same system with a fuller screen.
