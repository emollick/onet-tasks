**From:** Russell Davis, IT Director <rdavis@sinnissippicentral.com>
**Date:** Tuesday, October 13, 2026, 8:12 AM
**Subject:** FW: backups and the boards

Morning! Bruce's email is below and Debra has picked it up, so this one is yours now. I want backups to stop costing the floor anything: no more manual mode, no more slow boards, at any hour.

We have three SQL servers and nearly all the backup work lands on two of them while they're busy. Please work out how to spread it, which server does what and when, so we still meet DBSTD-014. Hector's trials and his idea are in the folder. He's on leave until November 9 and can't be reached, so use whatever of it helps.

What I need back:

1. **A schedule workbook (.xlsx).** Every backup of every database: server, day, start, stripes, expected length. Show the numbers that tell us it fits and meets the standard.
2. **The job code (.sql).** The procedure, whatever tables it needs, and the Agent jobs, ready for us to test. It has to keep working by itself when roles are swapped or a server is down. We swap for patching every month, oh, and it happened by surprise in September too.
3. **A memo to Debra (.docx, two to three pages).** She approves it. She runs operations and isn't a database person. What changes, what the floor will see, what happens with a server out, and anything she has to decide.

No new hardware, storage or software, Theresa was very clear on that. If someone else's job has to move, say which and to when and I'll go ask them. I'd like to switch over the week of November 2.

Oh, and Andre's inventory is from yesterday so it's current. Thank you!!

Russell
Sinnissippi Central Monitoring, Rockford

---------- Forwarded message ----------
**From:** Bruce Payne, Overnight Floor Manager
**To:** Debra Willis, VP Operations
**Cc:** Russell Davis
**Date:** Monday, October 12, 2026, 6:47 AM

Debra, we were on paper cards again Saturday and Sunday, two hours each, for backups. It's the busiest stretch of the night for us with all the panel test signals coming in. Then there's the slow spell at 1 most weeknights and the freezes after 3:30. My log is attached. Can somebody please fix the backups for good?

Bruce
