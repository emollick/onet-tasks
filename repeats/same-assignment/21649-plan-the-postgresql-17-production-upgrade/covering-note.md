Winona,

I've prepared the runbook and the version 17 `postgresql.conf`. The plan releases users at 20:15 on August 22, with the 25 per cent included, which leaves 105 minutes in the window.

**Needed on Friday, August 14**
- The runbook has to go to the Change Board that day to meet the five-working-day rule.
- Timothy has to send the first notice to department managers. The text is in section 7.

**Decisions for the Board**
1. **An exception to 8.2 for pgprd02 and pgdr01.** Their disks cannot hold both versions, so the version 14 files must be deleted before each rebuild instead of being kept seven days. The final version 14 backup stays until about September 13.
2. **No on-site standby at first if we back out.** Users would return to version 14 on pgprd02 alone, and pgprd01 would be rebuilt as its standby that evening. I read 7.1 as applying only to the release of the new version.
3. **That week's purge moves to Sunday, August 23, 14:30.** At its usual 17:30 it would run in the middle of the upgrade.

**The evening**
- The go / no-go is at 18:51. The latest "go" is 20:45, and a backout must begin by 21:00.
- After you and Helen approve, pgprd02 is rebuilt, and from then on there is no way back within the window.
- pgdr01 follows on Sunday. It still has 64 GB, so its separate values are in Appendix B.

**What is not yet proven**
- **The new settings have never run on version 17.** Brian's rehearsal used the packaged settings. I could check the file only on version 16, where it loads without errors. The database objects and the failover script also ran there on a small test copy with stand-ins for the version 17 views. A staging trial on Monday, August 17, must pass before we go ahead.
- **I can't promise a figure for the slow lookups or the purge.** The purge cleanup should need one pass over the indexes instead of three. Monday, August 24, is the first comparison with the baseline.
- **The present failover script would not work on version 17.** The corrected one is in Appendix A and is also tried on staging on August 17.
- **I assumed the `customer` table is in the `sales` schema.** The runbook checks this before the price function is changed.

Files are in output/:
- CHG-2026-044_PostgreSQL17_Upgrade_Runbook.docx
- postgresql.conf
