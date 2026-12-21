Terrence,

The new RUNCALC is done. December matches what the old box printed to the penny, on all 539 paid tickets and all 312 owner lines. January is run the way the old box would have run it, errors included.

**Don't send `OWN0126.OUT` to AP until Christine has read the memo.** It pays owners $4,380,706.51, which is $193,402.31 less than the tickets support. The old program misreads several things that are new in January's files:

| Problem | Owners short (over) |
|---|---|
| Two Krug LACT tickets with a comma in the barrels, paid as 1 barrel each | $102,273.64 |
| Twelve good tablet tickets skipped as duplicates | $90,998.02 |
| Eastern Kansas price stuck at the January 9 correction | $20,821.09 |
| Tablet times, trace BS&W, and the new Schrag tank | $2,419.09 |
| Three loads already paid in December | ($23,109.53) |

All of it can be fixed by correcting lines in the data files and running the same program again, so the method doesn't change. I tested that on a copy and the total came to $4,574,108.82. I recommend paying on that. Christine should decide by Wednesday the 18th.

**What I decided**
- **Missing source:** The old box ran version 3.2.7, but Marvin's source is 3.2.5. December showed two rates that aren't in the source: a 14.4 cent conservation fee, and a steeper gravity deduction on Kansas Common (KC) oil under 35. I used what December used. Christine should confirm both were authorized.
- **What December can't prove:** December had none of these January problems, so there I followed the 3.2.5 source.
- **Extra file:** I added a backup workbook with every ticket, every owner, and the exact line changes for Stephen.

**For Stephen and Duane**
- Duane needs to get the missing readings on tickets 14114, 31111 and 14140.
- Stephen should check whether his January pull missed loads from before 7:00 a.m. on February 1.
- The program lists tickets to look at on the screen. If an output file is already there and differs, it renames the old one instead of writing over it.
- I tested on Python 3.13 under Linux, not on your server's 3.12. Have Stephen run December there first, on a copy of the folder. Everything below the heading line should match.

Files are in output/:
- runcalc.py
- REG0126.OUT
- OWN0126.OUT
- January_2026_memo.docx
- January_2026_backup.xlsx
