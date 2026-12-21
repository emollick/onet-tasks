Winona,

I've prepared the runbook (32 pages, Word) and the new postgresql.conf for version 17. With the 25 per cent added, release is planned for 20:24, which leaves 96 minutes of the window.

**To go out on Friday, August 14**
- **Runbook to the Change Board members:** IT-PR-04 asks for five working days before the window, and the meeting on the 18th would be too late.
- **Timothy George's notice to department managers:** it has the same deadline. The wording is in section 3.

**Decisions for the Board on August 18**
1. **May we delete the version 14 data on pgprd02 and pgdr01 before seven days have passed?** Their disks can't hold both versions, so the plan needs this exception to section 8.2.
2. **Will you and Helen Rice be reachable by telephone from 18:45 to 20:45?** Deleting version 14 on pgprd02 is the point of no return, planned for 19:04. Your "go" must come by 20:40. The last moment to begin a backout is 21:00.
3. **Is it acceptable that a late backout runs for about an hour without an on-site standby?** I read section 7.1 as covering new versions only.

**What the rehearsal left open**
- **Configuration file:** four of our present settings no longer exist in 17, and the server would not start with the old file.
- **Failover script:** it relied on one of those settings, so I rewrote it.
- **Prices on the order screen:** they would have stayed frozen after the upgrade. The corrected price function is in Appendix A.
- **Saturday purge:** it would have started at 17:30, in the middle of the upgrade. It is held and run on Sunday.

**What is not yet proven**
- **Testing so far:** I ran the new file, the corrected objects, the upgrade and both backouts on small test databases, using 17.10 and 14.23. The memory setting, package installation, application services and pgbouncer could not be tried there. A full-size trial on staging is set for Monday, August 17.
- **Purge:** its cleanup should now read the indexes once instead of three times. Monday's trial gives the first real time.
- **Lot lookups and order recall:** I expect them to be faster, but nobody has measured it. We will know on August 24.
- **Five short steps:** no earlier timing exists for these, so they carry my own allowances, marked in the timetable.

pgdr01 has 64 GB, so its different values are in Appendix B. I had no copy of its present configuration file. Brian compares it with pgprd01's on August 19.

Files are in output/:
- PG17_Upgrade_Runbook_CHG-2026-044.docx
- postgresql.conf
