Susan, Stephen,

The script is written, and I've run it on Anderson. The master has 12,367 rows from 13,269 carrier records across the three phones. Every intake hash matches, and every return agrees with the carrier's own count.

| | T1 Anderson | T2 Griffin | T3 Wagner |
|---|---|---|---|
| Calls | 686 | 596 | 671 |
| Texts | 1,641 | 1,602 | 1,824 |
| Data sessions | 2,450 | 0 | 2,897 |

The 899 merged rows are 333 repeats across the two Peninsular returns and 566 duplicate Crestwave call rows. Three more records had no start time and are in the exceptions file.

To check it, I rebuilt the master a second way, and all 25 columns matched on every row. Every outgoing call or text between two of the phones also appears on the other phone within three seconds, so nothing is an hour off.

**Before the maps start Wednesday**
- **Missing locations (54 events, all in the exceptions file):**
  - **Peninsular:** ask for a manual look-up of 8103/20813576, 8103/20813577 and 8103/20813578. They account for 48 of Mr. Anderson's events over eight days between October 20 and November 5.
  - **Sunline:** ask about TAMPA 2-981-1, which is probably a temporary cell. It covers six Griffin calls on November 1, from 4:03 to 9:39 PM.
- **No start time:** three Wagner data sessions. Judging by the rows around them, they fall on October 23, October 27 and November 2. Crestwave may be able to supply the times.
- **Griffin has no data sessions:** Sunline's cover sheet says they were not requested. Only his calls can be mapped, and 502 of them have coordinates.
- **Griffin in the Panhandle, November 7–10:** Sunline logged 247 of his records in Central time. The master shows them in Eastern, an hour ahead of local clocks there.
- **Griffin's handset:** his IMEI changes on the afternoon of October 30.

**Where the layout was silent**
- A group MMS keeps one row per recipient.
- Calls to *86 are not flagged VM, because the phone's user was checking voicemail.

**For Stephen**
- Instructions are at the top of the script. If it can't trust an input, it stops, writes no master and says why. Read the warnings in the log after each run; Anderson has none.
- I tested it on Python 3.12 and on a made-up second matter, but not on a Windows machine.
- Load the master directly. Saving it from Excel can strip leading zeros and plus signs.
- The run log is stamped December 11, 2026, from my computer's clock. Rerun it on your laptop if you want the right date in the case file; the master should come out identical.

Files are in output/:
- call_detail_master.py
- 26-0117_call_detail_master.csv
- 26-0117_exceptions.csv
- 26-0117_run_log.txt
