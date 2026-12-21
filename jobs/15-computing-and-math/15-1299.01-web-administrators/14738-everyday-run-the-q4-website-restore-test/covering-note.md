Clyde,

The Q4 restore test is a **Fail**, and one part needs Ryan today. Last night's backup contains none of the 204 condition reports.

**What's wrong:** the reports moved to `documents/condition/` on October 19, but `backup.ini` was never changed to match. The old folder was deleted on November 2, so no set since then holds any reports. If we lost web01 today, the 74 reports added since the move would be gone, including 23 for the Holiday sale. The other 130 should be in the November 1 set, judging by its size and the change log, but I don't have that set to check.

**Needed from Ryan by 4:00 pm today** (I haven't contacted him):
1. Copy `documents/condition/` somewhere off web01.
2. Install the corrected `backup.ini` and `restore.py`, so that the 2:00 am backup picks up the reports.

**Fixed and retested:**
- **Registrations:** `restore.py` loaded only the first of our two databases, so bidders and registrations were missing. It now loads both.
- **Search:** `restore.py` didn't build the new search index, so search was down on the copy. It now builds it.

**After the fixes:** 15 of 17 addresses match the live site; the other two are condition reports. C5, C6 and C8 stay open, because last night's set can't be repaired. I tried the new `backup.ini` with stand-in files and all 204 came back, but the real proof is the next backup.

**Retest:** it's due by December 18. I've put it down for Monday, December 14, so Lorraine can have both results before the sale. Time to restore came to 1 h 51 min, without the reports. My run was scripted and took seconds, so I counted it as one minute.

**Before it goes to Lorraine:** I need to add my surname and the computer's asset number. The names and dates against the open actions are my proposals, so please tell me if any are wrong.

**Questions for you:**
1. Is there a copy of `/srv/scripts` anywhere other than web01? It isn't in the backup set, and a rebuild needs `restore.py`. I've logged this as problem 4.
2. Is the nginx file in the backup the one in use? It's dated June 8, before your June 11 redirect change, and I can't see an https redirect to www in it. This isn't in the record.

Ama

Files are in output/:
- WEB-RP-03F Restore test record 2026-Q4.docx
- restore.py
- backup.ini
