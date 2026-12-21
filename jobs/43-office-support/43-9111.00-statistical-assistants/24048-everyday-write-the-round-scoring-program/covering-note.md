Denise,

The program is done and both rounds have been run. 25-4 matches the issued workbook in every cell on all four sheets, and the merge file reproduces the two sample rows in Janet's field list. I also recalculated the scores for both rounds with a separate script, and they agreed.

**To run it:** put `wf_scoring.py` in the folder with the scheme table and the round's two files, then type `python wf_scoring.py WF-26-2 --issued 2026-05-22`, using your real issue date. If you leave the date off, it prints today's. I ran it on Python 3.13 here, not on the office machine, so please try it there once before May.

**If it can't read something:** it lists every problem with the file, line, lab, measurand and what was reported, and writes nothing until they are fixed. New measurands only need a row in the scheme table. A new unit conversion is a change to SP-07 section 4 and one line in the program.

**26-1:** 27 labs and 163 accepted entries. Please look at these before the letters go out:

- **Chlorine is not scored for anyone.** Twelve labs reported, but five were below detection. That leaves 7 results and SP-07 needs 8, so the 47.0 mg/kg is indicative only and all twelve letters show NS.
- **Lab 419, GCV, scores -220.76 (action).** They reported 19.91 / 19.88 as J/g, which is almost certainly MJ/kg. SP-07 says we don't correct units, so it stands. You may want to call them before the letter arrives.
- **Lab 251, ash:** the replacement values came in Monday 2/16, after closing, with "please use these instead". They were not used, and the on-time result stands (1.07, S).
- **Lab 608, bulk density:** the resubmission was on time, so it replaced the first entry.
- **Ash homogeneity** passed only on the expanded limit. Scores are not affected.

**Please check:**
1. Is Friday, February 20 the right issue date for 26-1? I assumed so from your note. To change it, rerun with a different `--issued` date.
2. Is code B alone right for a below-detection entry in another unit (lab 416, chlorine, "<0.01 %")? SP-07 doesn't say whether it also gets a U. I left the U off because there is no number to convert; scores are the same either way.

**One thing from 25-4, already issued:** lab 749 sent moisture twice. The 15:22 entry (5.91 / 5.89) is marked "corrected - balance tare", but the uncommented 15:42 entry (6.62 / 6.71) was later, so it counted and scored 3.82 (action). That follows SP-07, but they may have sent them in the wrong order. The earlier entry would have scored 0.05.

Files are in `output/`:
- wf_scoring.py
- WF-25-4_results.xlsx
- WF-25-4_merge.csv
- WF-26-1_results.xlsx
- WF-26-1_merge.csv
