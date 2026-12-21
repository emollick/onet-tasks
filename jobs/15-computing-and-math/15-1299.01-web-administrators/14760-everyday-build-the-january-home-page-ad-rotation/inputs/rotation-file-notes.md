# Home page rotation file

Notes for the banner module on www.comstockbasinsupply.com (module version 2.3).
Last edited by Hassan Kelley, September 3, 2026.

The module reads one JSON file per calendar month from `/config/home/`.
At page load it finds the current period, then draws one ad for each slot
at random, in proportion to the weights. Ads do not auto-advance.

File name: `homepage-rotation-YYYY-MM.json`, UTF-8.

## Top level

| Field | Contents |
|---|---|
| `file` | File name without the extension |
| `site` | `www.comstockbasinsupply.com` |
| `timezone` | `America/Los_Angeles` |
| `updated` | Date of last edit, `YYYY-MM-DD` |
| `updatedBy` | Network user name |
| `fallback` | One ad ID per slot, shown if an image fails to load. Use a standing house ad |
| `ads` | Every ad used this month, keyed by ad ID |
| `periods` | The month in date order |

## `ads`

The ad ID is the booking number in lower case, such as `hp-0402`.

| Field | Contents |
|---|---|
| `sponsor` | As in the booking log |
| `type` | `vendor` or `house` |
| `category` | As in the booking log, lower case |
| `slot` | `lead`, `mid` or `tile` |
| `image` | `/assets/home/YYYY-MM/` plus the creative file name. Standing ads are copied into each month's folder |
| `width`, `height` | Pixels, as numbers |
| `alt` | Alt text |
| `href` | Full landing page address with tags |

## `periods`

Start a new period whenever anything changes in any slot.

| Field | Contents |
|---|---|
| `start` | First moment of the period, with offset: `2026-12-07T00:00:00-08:00` |
| `end` | First moment after the period. It equals the next period's `start` |
| `slots` | For `lead`, `mid` and `tile`, a list of `{ "ad": id, "weight": number }` |

The first period starts at midnight on the 1st. The last one ends at midnight
on the 1st of the next month.

## The module rejects the file if

- the weights in any slot of any period do not add up to 100
- there is a gap or an overlap between periods
- a period uses an ad that is not in `ads`, or puts it in the wrong slot
- an ad in `ads` is never used
- the JSON does not parse

When a file is rejected, all three slots show the fallback ads from the last good file.
