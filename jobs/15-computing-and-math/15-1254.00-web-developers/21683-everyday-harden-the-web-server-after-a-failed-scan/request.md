**From:** Cheryl Romero <cheryl@cacheriverwellsupply.com>
**To:** Web desk <web@cacheriverwellsupply.com>
**Cc:** Jesse Lopez <jesse@cacheriverwellsupply.com>
**Date:** Tuesday, July 21, 2026, 8:52 AM
**Subject:** Failed card scan - need new web1 config files by Wednesday

We failed the quarterly card security scan yesterday with 12 items. The report is attached. The rescan is booked for 1 am Friday, and Jesse will load the changes Thursday night after Lauren's QuickBooks sync finishes.

Please rewrite the config files for web1 so that:

1. All 12 failing items are fixed. Take care of the low and info items too.
2. The firewall lets in only what is in the table in Jesse's notes and blocks the rest.
3. The content security policy is really on. It has been report-only since July 1. Use the reports to work out what to allow. Checkout, the install videos, the contact map and the analytics all have to keep working.
4. Login attempts are limited. Somebody pounded on the login page for almost three hours Thursday night. It doesn't look like they got in. A customer who gets the password wrong three or four times should still be able to sign in, and so should all of us when we start at 7.
5. /admin opens only from the shop and over WireGuard.

Send one zip with:

- nginx.conf, cacheriver-shop.conf, shop-pool.conf and nftables.conf, complete and ready to drop in under the same names. If you add a file, say where it goes.
- A one-page install note for Jesse (.txt or .md): what order to load things, what to check after each step, and how to back out.

Attached are the scan report, the four current files, Jesse's notes on the server, the policy reports for July 1 to 20, and the access log from Thursday 6 pm to Friday 10 am.

I need it by 5 pm Wednesday so Jesse can read it first.

Cheryl
