Evelyn, the note, both tables and the routine are ready. Two places need a crew before the 3 December flight:

| Action | Where | Why | Reaches our limit |
|---|---|---|---|
| **Crew this week** | 19+60 to 20+20 | Squeezed | First half is already past it; second half about 2 Dec, possibly 14 Nov |
| **Crew by 20 Nov** | 12+70 to 13+00 | Pulled; start at about 12+89, where the ground has torn | About 27 Nov (likely 21 Nov to 4 Dec) |
| **Watch** | 19+30 to 19+60 | Squeezed | About 20 Dec, possibly 24 Nov |
| **Watch** | 17+20 to 17+80, the new pipe | Pulled | About 24 Dec, possibly 9 Dec |

The other 35 segments are OK under the PI-TN-031 rules. The movement figures match the survey crew's monuments to within 0.13 ft in all 22 comparisons. The dates assume the last month's pace holds.

**What I decided**
- **Reference areas:** I used only RA-1, RA-2 and RA-3. RA-4, RA-5 and RA-6 are now sliding too, by about 1.5 to 1.9 ft since August, and monument GM-6 beside RA-4 confirms it.
- **September repair:** 17+20 to 17+80 is rated as HDPE, with stretch counted from 24 September. The regraded ground there (17+20 to 18+10) couldn't be matched from September to October. Those rows are estimated and marked INFERRED.
- **Two borderline OKs:** 16+90 to 17+20 and 20+20 to 20+50 show no change I can tell from zero, but they are close enough to their limits to merit a survey shot at each end.

**Before your 2:00 call:** does the PRV-9 vault move with the ground? The stationing sheet calls it "fixed", but the ground there has gone 1.5 ft south and its wall seal is weeping. I rated the last segment OK on the rule that pipe moves with the ground. If the vault is holding still, that rating is wrong, so please have it looked at this week.

**For Patrick on 3 December:** I started over rather than build on Pedro's script. He should:
1. Put the new ortho in the data folder and add its row to `flight_log.csv`.
2. Run `python cordero_movement.py --data <data folder> --out <output folder>`, keeping `settings.json` beside the script.
3. Read `run_check.txt`, which flags anything that needs a person to look.

I tested this with a made-up fifth flight and it ran without touching the code. If pipe is replaced or ground is regraded before then, it needs an entry in `settings.json` first.

Files are in output/:
- Cordero_note_to_Evelyn.docx
- station_movement.csv
- segment_status.csv
- cordero_movement.py
- settings.json
- run_check.txt
