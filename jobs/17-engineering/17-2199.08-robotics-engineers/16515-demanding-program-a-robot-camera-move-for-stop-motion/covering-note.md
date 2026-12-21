Christine, the move file, the program and the one-page note are done. The move passes every check I can run on a computer, but nobody has seen it on the arm. Today's file is for checking only: **don't shoot on it**. Logan needs to touch off again on Monday, and you then run the program once more.

**What you should know**
- **The plinth has to move from hole 4 to hole 6.** I tried all seven, and 6 is the only one where the arm can do the whole shot. The pins alone can leave the camera more than Danielle's 1 mm off, which is why the new touch-off is needed.
- **The camera hangs upside down.** Right way up, the arm's wrist would scrape the table by the fence. Danielle asked to be told before she sets the monitor, and it's in her note.
- **One stretch isn't exactly Michael's.**
  - Since Steven slid the tower 5/8", Michael's path clears it by only half a millimeter, and Igor's rule is 15.
  - Between 1011 and 1082 the camera eases back up to 17 mm (0.67"), inside Danielle's 3/4". The center of frame, focus and horizon are unchanged.
  - The tower will look about 15% smaller at its closest. Danielle should say whether she can live with that.
- **Her three locked places match Michael's view, and nothing is re-timed.**
- **Orrin:** the arm and camera stay at least 127 mm (5") from the farmhouse and porch, all the way from HOME to HOME. He should still be off the porch for the first full run.

**Two problems with Thursday's touch-off, both handled**
- The probe wasn't switched on at the pendant, so I worked from the arm's joint angles instead.
- Marker M5 is 6.7 mm from where Steven surveyed it, so the program ignores it.

**Running it on Monday**
1. Put `make_sh070.py` in the folder with the other files, along with Logan's new `touchoff_0615.csv`.
2. Type `python3 make_sh070.py`. It uses the newest touch-off. It needs three free add-ons, and the install line is at the top of the program.
3. If something doesn't check out, it says why and doesn't make a file.

Please try it once before Monday so the add-ons aren't a surprise.

**What I assumed**
- The lens focus marks are measured from the mark on the camera body, as usual.
- The tower moved exactly 5/8". Step 6 of the note has a spacer check for that.
- The lights are where Danielle taped them on Thursday.

If the tower or a light moves again, the program needs changing, not just re-running.

Files are in /work/output:
- sh070_move.csv
- make_sh070.py
- sh070_note.docx
