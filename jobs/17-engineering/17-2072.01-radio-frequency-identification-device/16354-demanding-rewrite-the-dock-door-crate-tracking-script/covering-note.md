Rosa, the door log is fixed. Betty can invoice 13 crates on 6 orders Wednesday, $466 in all, and should sit on 5 more.

**What was wrong:** the old script guessed direction from the antennas and logged 1,453 of 1,812 trips out as "in". The new one goes by which beam breaks first. Since the clocks changed on March 8 it had also been putting the wrong order on every line.

**Tunde's question:** no. The power is already at the legal limit, and crates are being missed because they go quiet after one read, not because the signal is weak.

**Before Wednesday**
- **Scan the floor.** I only charged where the driver's count also says crates are short, but nobody has checked the floor since March 1. The note says which crates to look for.
- **Call two customers.** Sickles St says her movers have the rest, and the Montessori says to check the annex. Both are past the 7 days, so I charged them, but those are the likeliest credits.
- **Watch for 10-01104.** Two crates carry that number. One is on your floor, and the other is the one we're charging Hudson Heights for.

**Good to know**
- The door still misses 2 or 3 crates in 100, so `door_log.csv` shows 29 crates as out that were counted back. I added a third sheet, "Do not charge", listing them.
- I couldn't trace last month's wrong charge, because the door records only start March 2.
- The new reader settings haven't been tried on the door. Load them after closing, keep the old file, and run the short test in the note. They make the reader keep listening to each crate, ignore faint reads, and stop 1 second after the beams clear. Power is unchanged.

**For Brian:** put `door_log.py` in the folder with the reader exports, the tablet file, the reader's system log and the tag print log, then run `python door_log.py`. It rebuilds the whole log each time and prints anything to check.

Files are in output/:
- door_log.py
- door_log.csv
- crates_to_charge.xlsx
- door1_profile.json
- door_note.docx
