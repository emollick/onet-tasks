**From:** Wei Bennett <wbennett@millcreeklinentn.com>
**To:** Dmitri Aguilar <daguilar@millcreeklinentn.com>
**Date:** Thursday, June 11, 2026, 8:14 AM
**Subject:** Nightly route posting is broken

Hey Dmitri,

Can you take this one today? The job that posts route tickets into LinenBill has been falling over every night since Monday, and billing is a mess because of it. Carmen's email has the blow by blow. The RouteTap handhelds got a new version over the weekend, so I'd start there. I stuck their release notes in too.

I commented out the cron line first thing this morning and then made you a copy of the database, so nothing has moved since. The script, this month's log and the three route files still sitting in the inbox (Monday, Tuesday, Wednesday) are all attached.

What I need back:

- **route_post.py**, fixed. Same file name and same options, since the Post Routes button calls it too. And if somebody hits that button twice, it shouldn't hurt anything.
- **linenbill.db**, cleaned up, with all three days posted once and the stock numbers right. Carmen's staying out of the system, so I'll just drop your copy in over the live one.
- **A short write-up in Word**, a page or so, that I can stick on the ticket and forward to Carmen. What broke, what you changed, and the numbers for each day so she can check them before she bills.

I'd like it all back by late afternoon. I want to turn cron back on for tonight's 8:30 run, and Carmen runs invoices first thing tomorrow.

Not every handheld has necessarily updated yet, so don't assume tonight's file will look like last night's.

Thanks man,
Wei
