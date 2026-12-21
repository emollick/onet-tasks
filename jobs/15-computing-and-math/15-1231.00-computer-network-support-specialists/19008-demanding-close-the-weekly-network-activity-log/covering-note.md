Hi Dana,

The week 7 log and the one-page cover note are finished and can go out as they are. The log has 34 entries, 12 of them interruptions: 69.5 planned minutes and 133.8 unplanned. Your own items are in `reply_to_dana.md`.

**Please act on these today**
- **Keep the raw syslog files in-house.** They show what looks like Ravi's password, typed into a user name box on Tuesday, and the new monitoring string from CHG-2616. Both need changing. Neither appears in the files I'm handing over.
- **Ontario was still down at midnight Sunday**, which is where my files stop. Guadalupe needs the end time for all three rooms there as soon as you have it.

**For Guadalupe**
- The cold rooms sheet lists 19 gaps in 13 of the 18 rooms. I worked the minutes out from network records and the gateway data sheet, not from the historian itself.
- One end time is an estimate: the Ontario walk-in freezer on Wednesday.
- The Long Beach gap on February 8 began at 11:38 pm, not 11:51 pm as week 6 said. It is logged as a correction, and week 6 is untouched.

**Where the log differs from the notes and calendar**
- **Burbank fiber swap (CHG-2614):** the link came back at 2:19 am, not 1:59, so it ran 19 minutes past its window.
- **lax-core-2:** it did not restart on Tuesday. Its uptime counter rolled over.
- **Ontario, Wednesday:** the main switch did restart, at 2:43 am, and cut the kitchen off for almost 7 minutes.
- **log-b:** it has no 23-minute gap on Thursday. Its clock had been running slow since my memory job on Tuesday, and I have corrected the times.

**What the log can't show:** on Wednesday from 2:31 to 3:19 am, neither log server recorded LAX, Ontario, Burbank or Long Beach. Other records cover most of that time, but 8 messages from the Burbank router are still unexplained. The log and the cover note both say so.

Josiah

Files are in output/:
- NAL-2026-W07.xlsx
- NAL-2026-W07_cover_note.docx
- reply_to_dana.md
