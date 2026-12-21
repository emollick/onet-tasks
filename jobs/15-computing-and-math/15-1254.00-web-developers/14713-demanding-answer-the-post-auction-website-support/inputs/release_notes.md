# bid.habershamvail.com release notes

Newest first. Times are Eastern. Internal.

## 2026.02.2 (Monday 9 February, 07:30)

- PART-19 Partner feed, v1: the access key is no longer read from the query string, because it was being written to proxy logs. Send it as `Authorization: Bearer <key>`. Existing keys are unchanged. Partners were told by post on 12 January.
- SALE-204 Sale 2614 closing schedule loaded, 420 lots.
- WEB-611 Corrected the spelling of "appliqué" in the textile filters.

## 2026.02.1 (Monday 2 February, 07:30)

Theme: lighter lot page on phones. Lot page script down from 212 KB to 171 KB.

- WEB-588 Dropped the number-format library. Bid amounts are now formatted with one lookbehind expression in `bid-panel.js`. Saves 14 KB. Tested on current Chrome, Edge, Firefox and Safari.
- WEB-590 The countdown now runs in the browser from the lot's closing time. The once-a-second call to `/time` has been removed. About 60% fewer requests on sale night.
- WEB-593 Compact countdown header. "Closes Tue, Feb 10, 8:29 PM ET" became "Closes Tue, Feb 10, 8:29 PM" so it fits on one line at 320 px. Reminder emails use the same format.
- WEB-597 "Confirm bid" button replaced by the slide-to-confirm control (pointer and touch), to cut accidental bids.
- SEC-88 Password reset links are now strictly one-time. The link is retired the first time it is opened. It was previously retired when the new password was saved.
- WEB-601 Pickup passes: the button is greyed out for 24 hours after a card payment and then becomes active without further action.

## 2026.01.2 (Monday 19 January, 07:30)

- SEC-85 Sign-in codes are live for all accounts. "Email me a code" on the sign-in page sends a six-digit code, good for ten minutes. A password can be changed from the Account page after signing in this way.
- OPS-140 Bid intake: when the write queue on a node is slow, the node answers 202 in place of 201, holds the bid in memory, and writes it to the ledger when the queue clears. The page shows "Bid received. Confirming..." until the bid is written.
- INF-31 Proxy: request body limit set to 10 MB on all routes.
- CON-72 Consignment form wording: "up to 25 MB per photograph, 20 photographs".

## 2025.12.1 (Monday 8 December, 07:30)

- INV-40 Invoices are now PDFs at `/invoices/<sale>-<number>.pdf`, linked from the invoice email so that buyers' offices can open them. Replaces the invoice page in the account area.
- MAIL-22 One-click unsubscribe header added to the three mailing lists (Weekly Highlights, Sale Alerts, Gallery Events). Each list keeps its own opt-outs.
