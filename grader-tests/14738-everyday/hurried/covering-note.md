Clyde,

The Q4 restore test is done, and the result is **Fail**. The condition reports are not in our backup. Everything else passes after corrections to `restore.py`.

**Needed today, from Ryan**
- **Install the two corrected files before 4:00 pm.** Tonight's 2:00 am backup will then include the reports.
- **Copy `documents/condition` from web01 to a second safe place.** 74 of the 204 reports have never been in an offsite backup. They include all 23 for the Holiday sale and all 9 for sale 432.

I haven't contacted Ryan, so please pass this on or tell me to.

**What I found**

| Problem | Cause | Status |
|---|---|---|
| All 204 condition reports missing | They moved to a new folder on October 19, which was never added to the backup. The old folder was deleted on November 2. | `backup.ini` corrected; open until a new set passes |
| Bidders and registrations not restored | `restore.py` loaded only the first of the two databases | Fixed, passed on the second run |
| Search unavailable on the restored site | `restore.py` did not build the new search index | Fixed, passed on the second run |

- **Older reports:** the other 130 should be in the November 1 sets, as they stood on October 19. I didn't have those sets to open, so please keep them until the retest passes.
- **The `backup.ini` fix:** I tried it with 204 stand-in files, which were backed up and restored correctly. It has not yet run on the real reports.
- **Time to restore:** 1 h 51 min against the 4-hour target. That is 110 minutes of standing allowances plus a scripted run of a few seconds, and it doesn't include restoring the reports.

**Retest:** the plan requires one by Friday, December 18. I've proposed Monday, December 14, using a set made after the fix, so that we know before Wednesday's sale.

**Before the record goes to Lorraine**
- My surname needs adding in two places; it is marked in brackets.
- The run times are in Eastern time, converted from my computer's UTC clock.
- The retest date and Ryan's tasks are my proposals, not yet agreed with anyone.
- I also suggested four small changes to the plan and change log, so that a missing folder is noticed sooner.

Signatures are blank. `backup.py` needed no change.

Ama

Files are in /work/output:
- WEB-RP-03F Restore test record 2026-Q4.docx
- restore.py
- backup.ini
