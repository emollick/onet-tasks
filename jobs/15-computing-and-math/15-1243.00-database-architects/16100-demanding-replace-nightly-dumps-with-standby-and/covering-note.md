Ruth, the workbook, configs, runbook and memo are done, and nothing has been run on a live box. Please read the one-page memo first.

**With what we own, we can meet every time and retention limit on January 1 for one failure at a time, if you say go in writing by noon on Wednesday, November 18.** The 35 days of history must begin by November 27, and Sunday, November 22 is the only outage before then. If we miss it, we start January 9.5 days short.

| | Limit | Our worst case |
|---|---|---|
| db1 dies | 60 min | 52 min |
| Bering Drive lost | 4 h | 57 min |
| Records destroyed, found later | 4 h | 3 h 40 |
| Most data lost, any of these | 5 min | 2 min |
| Oldest plate read in any copy | 60 days | 57.9 days |
| vault1 disk | 10.9 TB | 9.4 TB |

Ten of the 52 minutes are my allowances, because nobody has timed those steps. The December 6 outage will.

**What we cannot meet**
- **Bering Drive lost and records destroyed together:** 8 h, over by 4 h.
- **db1 dead and records destroyed together:** 5 h 29, over by 1 h 29.
- **Records destroyed just before a 6-hourly backup that fails:** 4 h 22, over by 22 minutes. Damage done early on December 6 takes the same time.
- **A second server failing before the first is repaired:** 3 h 40 plus the repair, against 1 hour.

**What you would be agreeing to**
- Plate search drops from 21 days to 14. Keeping 21 would put plate reads at 64.9 days in the backups.
- The 12 monthly archives are destroyed on December 17.
- The bucket gets a 40-day lock that nobody can lift, including you.
- All three Sundays before the freeze are used: November 22, December 6 and December 13.

**Blanks other than passwords and keys**
- **Bucket address:** it is not in the folder. A script reads it from vault1's existing settings.
- **Database access file (`pg_hba.conf`):** I give two lines to add, not a whole file. The live one holds addresses I don't have.
- **Phone numbers:** Stephen writes them into the runbook by hand.

**What has been tested**
- I ran most of the scripts against stand-ins, not real PostgreSQL, pgBackRest, disk encryption or the bucket.
- The disk-encryption, disk-unlock, photo-sync, photo-check and backup-expiry scripts have only had a syntax check.
- The runbook rehearses the index rebuild on December 1. Full restores follow on December 15 from vault1 and December 16 from the bucket.

**Questions for you**
1. Who covers November 25 to 30, while Stephen is away? Nobody who can do this work is on duty those days.
2. Can you show multi-factor login on the VPN and server consoles? We attested to it on October 12, but nothing in the folder proves it. If not, the insurer must be told.
3. Who besides Stephen may fail over without calling you? The 60 minutes leaves 8 to spare.

**Questions for Scott and Lucas**
1. Can the application reach db2? If not, there is no failover. The runbook tests this on December 2.
2. Is our internal DNS served from Bering Drive? If so, Procedure B uses the address instead of the name.
3. What operating system does the application server run, and where are the signature files kept? The signature files are not shown in any backup I could find.

Files are in output/:
- memo.docx
- recovery_plan.xlsx
- runbook.docx
- configs.zip
