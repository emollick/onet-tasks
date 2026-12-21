Ed,

The patch, both scripts, the tests, the workbook and Greg's memo are done. In your copy, the March 1-15 invoices come to **$25,416.90** and settle everything I found back to October 1.

| | Amount |
|---|---|
| March 1-15 work | $23,817.30 |
| Earlier visits never billed, or billed too low | +$10,280.15 |
| Credits we owe customers | −$8,680.55 |
| **Invoice total** | **$25,416.90** |
| Too old to bill under the customers' schedules, so left off | $7,047.50 |

**Before Monday**
- **Privacy problem.** 17 Kernan visits, with Kernan's patient record numbers, were printed on two of Harbor Point's December invoices. It is first in Greg's memo, and he should see it this week.
- **You can put the new `sync_customers.py` in now.** It works on the unpatched database. The old one will mangle Upper Mohawk and delete Sauquoit Creek at 2:05 tonight. If that happens first, the patch repairs it.
- **Don't run the old invoice script on Monday.** It can't count past BSL-1000. On a copy, ten of the thirteen invoices took that number and only the last one survived.

**Tickets I didn't do as asked**
- **39 (Burrstone calls):** not changed. Their signed schedule sets the half-hour minimum.
- **40 (re-price old invoices):** sent invoices stay as they were. Each correction is its own line on the new invoice.
- **36 (Sven's setting):** it's on now, but only after I rewrote the sync. With the old sync it would have deleted customers' jobs.

**What I assumed**
- The signed schedules win wherever the database disagreed.
- The 60- and 90-day limits count from the visit to March 23.
- Harbor Point's invoice is an $869.00 credit, taken off what they already owe.

**What changes for people**
- Desk now refuses time changes on an invoiced job, so late timesheets go through Jennifer. The steps are in `HOW_TO_RUN.txt`.
- The invoice run holds any new customer until its signed terms are keyed in. Floyd Avenue is the first, and the binder has no schedule for it.

**How it was tested:** all the tests pass, and a separate calculation from the signed schedules gives the same total for every customer. It also matched on 150 made-up versions of this week's edits and syncs. I couldn't run Dispatch Desk or its older SQLite here, so please do the five-minute Desk check in `HOW_TO_RUN.txt` on Sunday night.

Monday's figures will differ where jobs are edited this week. Jennifer still adds the translation lines afterwards.

Files are in output/:
- HOW_TO_RUN.txt
- patch_dispatch.py
- run_invoices.py
- sync_customers.py
- test_dispatch.py
- dispatch_2026-03-17_patched.db
- March_1-15_invoices.xlsx
- Memo_to_Greg.docx
