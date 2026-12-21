# CaseLine 8.4.0 release notes

Dequindre Systems, Inc. Internal and customer-facing. Owner: Keoni Herrera. Published 14 July 2026.

Back office: Sunday 19 July, all customers.
Handhelds (CaseLine Scan): ring 1 Monday 20 July, ring 2 Monday 27 July, ring 3 Monday 3 August, ring 4 Monday 24 August.

## Handhelds

- **New label parser (CL-4471).** Table-driven, replaces the 2019 parser. Adding a label field is now a one-line change. Dates on the label are stored as real dates.
- **Label UOM on the item (CL-4502).** New field `label_uom` on the item master. Set it to `KG` for kilo items. Leave it blank for pound items. Existing items come across blank. 8.3 handhelds do not read this field.
- **Faster picking (CL-4390).** The "No weight on label - key weight" screen is now optional. With `confirm_missing_weight` off, the app takes the item's nominal weight and moves on. Off by default. Pickers at two pilot sites saved about four seconds a stop.
- **Offline queue v3 (CL-4418).** Picks made in the freezer no longer wait on the network.
- **Battery.** Scanner sleeps after 90 seconds on TC52.

## Back office

- Item change log now shows who and when.
- Invoice adjustments take a memo, 40 characters.
- Nominal weight can be edited in bulk.

## Customer settings (Admin > Customer > Scan)

| Setting | Values | Default in 8.4 | Notes |
|---|---|---|---|
| `gs1_parser` | `v1`, `v2` | `v2` | `v1` is the 8.3 parser. Whole customer, not per item or per handheld. Handhelds on 8.4 pick the change up at next sync. Removed in 8.6. |
| `confirm_missing_weight` | `true`, `false` | `false` | Handhelds on 8.4 only. |

## Going back to 8.3.6

- Handheld by handheld, by uninstall and reinstall. Allow 20 minutes a unit, on site or with the customer's IT on the phone.
- Queue v3 cannot be read by 8.3. Sync and empty the queue first. Picks still on the handheld are lost.
- The back office stays on 8.4. It works with 8.3.6 handhelds.

## Dates to know

- **31 August 2026:** sync API v2 is switched off when the old hosting contract ends. 8.3.x handhelds sync through API v2 and will stop syncing after that date. 8.4 uses API v3.
- 8.6, planned for Q1 2027, removes the v1 parser.

## Known issues at release

- CL-4533 TC52 vibrates twice on a voided case. Cosmetic.
- CL-4540 Memo field on adjustments cuts off at 40 characters without a warning.
