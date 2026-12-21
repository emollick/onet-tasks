Marvin,

The matches, the program and the write-up (four pages, Word) are done. Your gear does know a sawlog. It mostly doesn't know a thinning.

| Pieces off the pilot decks | Named | How often the name is right |
|---|---|---|
| 12 inches and up | 214 of 240 (89%) | All 108 we could check against a staple; we figure 99 in 100 or better |
| Under 12 inches | 112 of 334 (34%) | About 97 in 100 by our estimate, could be as low as 90; no thin log was stapled, so it can't be checked directly |

Everything else in `matches.csv` is blank, including all 68 deck 9 pieces.

**Hadley addendum:** We can give Diana a statement, but it has to say section 4 is not met. We named an estimated three to five in ten Hadley pieces, and the addendum needs 80%. None of the stapled logs were Hadley. October settles on gross scale. The wording is in the write-up, ready for someone at Calapooya to sign. If the Moores want the recovery share, run Hadley through Line 2 by itself; section 4 allows that.

**This winter:** Don't switch it on for the whole yard. Use it for the fir sawlogs on decks 1 and 2, about 5,300 logs, and search only the loads you're feeding. Keep stapling one sawlog per load for now. Leave it off for the thinnings, hemlock, cedar, poles and carryover.

**Please check or know about these:**
- **Tag sheet:** As written, it disagrees with the program on 9 pieces. I believe the sheet is wrong on all 9, from swapped digits and piece numbers written down one late. The 108 for 108 depends on those corrections, so please have Charles and Brian look at the list in the write-up.
- **Unscanned logs:** 68 logs went to the decks without a scan when the yard PC locked up on August 19. Their pieces can't be named.
- **Encoder wheel:** It was losing up to 8% of the length before Vernon replaced it. The program corrects for that and prints the slip for each day.

**For Brandon:** keep `match_logs.py` and `noise_model.json` in the same folder and run:

`python match_logs.py YARD.dat LINE2.dat --tickets load_tickets.xlsx -o matches.csv`

It takes a few minutes. He'll only need `fit_noise_model.py` if a curtain or the species changes.

Files are in output/:
- matches.csv
- writeup.docx
- match_logs.py
- noise_model.json
- fit_noise_model.py
