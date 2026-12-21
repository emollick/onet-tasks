**MEMO**

**To:** Web Administrator
**From:** Sandra Williams, IT Manager, Seven Mountains Breeders Cooperative, Centre Hall
**Date:** Tuesday, June 9, 2026
**Re:** New backup job for web01

Hi there,

You'll remember the disk scare in May. We got lucky. Afterward Tariq and I looked at his old backup script and it only covers www and members. Nothing we've added since is in it: not orders, not sires, not the call-in board. So I'd like it replaced.

What I'm after:

- Every night, everything that's live on web01: files, databases, and whatever server setup we'd need to put it all on a fresh machine. Isabella's register says what's live and what isn't worth keeping.
- One copy on the NAS and one at the Reedsville depot. Emeka's email has the details and the limits.
- On the NAS, keep 14 nights, 8 Sundays and 12 firsts of the month. At Reedsville, the last 7 nights and the 12 monthlies.
- Orders every hour as well. Peggy says her desk could retype an hour of orders but never a day. Just the database is fine. Keep two days of those in both places.
- An email to webalerts when something fails. The old one says "backup complete" no matter what happened!
- A restore script, so we can bring back one app, or all of it, from whatever night we pick, using either copy. Tariq did it from memory in May and I don't want to see that again.

Oh, and the passwords shouldn't sit in the script anymore. Emeka set up a login for it.

Please send me one zip with the scripts, any settings or exclude files they use, and the cron file, laid out so Emeka can drop it onto web01 on Thursday the 18th. Comments at the top of each script on how to install and run it are plenty. Isabella is writing the recovery plan itself, so no need for a document.

Dana brought whoopie pies, they're in the break room. Go soon.

Thanks so much,
Sandra
