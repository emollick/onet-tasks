# Outage center page: handover note

Fenwick Row Digital for Catoctin Potomac Energy (CPE)
Build 0.9.3, delivered Friday, February 6, 2026
Contact: Josiah Vargas, josiah.vargas@fenwickrow.com

## Files

| File | Purpose |
| --- | --- |
| `report-outage.html` | The page |
| `report-outage.css` | Styles |
| `report-outage.js` | Outage list and report form |
| `cpe-logo.svg` | Reversed logo, supplied by CPE, 220 x 40 |
| `areas-sample.json` | One response from the areas feed, saved during the February 3 ice storm |

The page does not use the CMS. It is served from its own static host so that it
stays up in a storm, and the files go out exactly as they are in the folder.
Page address: `https://outages.catoctinpotomac.com/`. All five files sit in the
same directory.

## Services

Both services come from CPE's Outage Management System (OMS). In production they
are on the same host as the page, under `/api/outage/v2`. Build 0.9.3 still points
to our staging server, which is shut off outside our network.

### GET /api/outage/v2/areas

Rebuilt every five minutes. See `areas-sample.json`.

- Only areas with at least one customer out are listed.
- `updatedAt` and `estimatedRestoration` are Eastern time, `YYYY-MM-DD HH:MM`.
  Customers see the same clock time, with no time zone conversion.
- `estimatedRestoration` is `null` until a crew has assessed the damage.
- `crewStatus` is `assessing`, `assigned` or `onsite`.
- `areaName` and `cause` are typed in by dispatchers. `cause` is internal and is not
  shown to customers.

### POST /api/outage/v2/reports

JSON body. The names are fixed by OMS.

| Field | Type | Notes |
| --- | --- | --- |
| `problemType` | string | `out`, `partial`, `flicker`, `wire`, `pole` |
| `streetAddress` | string | Required |
| `zip` | string | Required, 5 digits |
| `phone` | string | Required, 10 digits, no punctuation |
| `accountNumber` | string | 10 digits, or an empty string |
| `noticedAt` | string or null | `YYYY-MM-DDTHH:MM` |
| `notes` | string | Up to 500 characters, may be empty |
| `smsOptIn` | boolean | |

Replies:

- `201` `{"reportId": "OR-26-0048213", "areaName": "Brookland", "estimatedRestoration": "2026-02-03 23:30"}`
  (`estimatedRestoration` may be `null`)
- `422` `{"errors": [{"field": "zip", "message": "We do not serve this ZIP code."}]}`
  The messages are written for customers and can be shown as they are.
- `503` during OMS maintenance, with an HTML body. Customers should be told to call
  1-888-555-0142.

## Status

- Layout and wording were approved by CPE Storm Communications on February 3.
- Checked by us in Chrome 144 and Safari 26 on macOS.
- The outage map was dropped from this release.
