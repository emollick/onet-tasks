**From:** Anita Khoury, Operations Manager <akhoury@lilaccitytrustadmin.com>
**To:** Thuy Flores, Database Administrator
**Date:** Thursday, July 9, 2026, 8:20 AM
**Subject:** Hour bank posting is wrong for June and July coverage

Thuy,

The hour bank posting has been giving bad results since we moved it from Access to Postgres in May. Two runs have gone through the new function: April work month (June coverage) and May work month (July coverage). Peggy's desk has eight open tickets. March and earlier were posted in Access, and the auditors tied those out.

Please find what is wrong in post_hour_bank, fix it, and correct the two months. Check the whole function against the trust's posting rules, not only what the tickets mention.

I need three things by noon Monday the 13th:

1. A SQL script to run on production Monday evening. It should install the corrected function, then reverse and repost both runs. If any part fails, nothing should change. Note in the function what you changed.
2. A SQL script of checks we can run after every month's posting, starting with the June work month on July 21. It should show plainly whether a run passed, and which members to look at if it didn't.
3. An Excel workbook for Peggy Hughes. Put the members whose coverage status changes for June or July on the first sheet. Then list every member whose June or July line changes, with old and new figures. On a last sheet, answer each ticket in words her staff can repeat to the member, including any where the system was right.

Post strictly by the rules. Peggy will decide what to do about anyone who loses a month they were told they had.

Attached are last night's dump of the hour bank database (Postgres 16, plain SQL, loads into an empty database), the posting rules, and the ticket export. June reports are still coming in to production, but nobody will post or reverse a run before you do.

Anita

Attachments: hourbank_2026-07-08.sql, Hour_Bank_Posting_Rules_Rev6.pdf, helpdesk_tickets_hour_bank.csv
