**From:** Graciela Johnston <gjohnston@normanskillfuel.com>
**To:** Jordan Butler <jbutler@normanskillfuel.com>
**Date:** Tuesday, January 13, 2026, 9:12 AM
**Subject:** getting the website backups going again

Hey Jordan,

After the mess in December I'd like our website backups running again. Nothing has come down to the office since we moved to web01 in August.

What I'm after: every night, backup01 pulls down all three sites (main, orders, SDS) and the two databases. Keep the last 14 nights plus the last 8 Sundays, and stay under the 60 GB Arthur gave us. If a night fails, email webteam@normanskillfuel.com. No need to hear about it when it works.

Then a restore script to go with it. We should be able to put back one whole site, just its files, just its database, or a single file, from whichever night we pick, and leave the other sites alone. Have it ask before it overwrites anything, and save a copy of what's live first.

I'd also like a one-page restore sheet for Patrick and Heather, since they carry the on-call phone. They're fine at a command line but they don't know these sites. It's getting taped up by the rack, so make it a PDF.

Send me one zip with the scripts, any config, the cron entry, a short install readme for Arthur, and the sheet. He's putting it on backup01 on Tuesday the 20th, so Friday is fine. You don't need to get on either box yourself.

Everything's in the folder: my notes on web01, what Arthur pulled off both servers yesterday, the December email, and Richard's old script. That one's only there for reference, so start over if that's easier. There's also a cut-down copy of the server with small database dumps, so you have something to run against.

Thanks!
Graciela
