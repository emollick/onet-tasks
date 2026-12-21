Brenda,

The script, bug list, Palmetto Bend results and two-page note to Larry are ready. **Please read the Line 22 part before the note goes out: our October report called Line 22 clean, and it isn't.** Larry cut its treatment money on the strength of that.

**What the note tells Larry**
- **Line 22:** All four taps carry 240,000 to 750,000 sulfate reducers per mL in February. Most are *Archaeoglobus*, which the September sequencing primers can't see. Sulfur's gene test on the September extracts found sulfate reducers at all three taps she could still run.
- **April list:** Five taps rose tenfold or more: 14-MP11.4, 14-MP19.6 (the old 14-V-0196), 22-MP09.9, 14-MP07.8 and 31-MP03.3.
- **Can't call yet:** PLC-TK-4's February bottle arrived at 27.5 °C with no preservative, so I threw the number out. He needs a resample before he closes the list.
- **THPS:** It killed over 99% of live cells at the three flowing taps but only 42% in the blind leg. By late February, live cells at MP07.8 were at six times the pre-slug level.
- **Other October errors:** Four September counts moved a lot. Methanogens were reported "not detected" when that test couldn't detect them.

**Questions for you**
1. Can we re-run 22-MP09.9's September sample before Larry spends $38k there? Its rise rests on one September reading. By the notes, half that filter should be in the -80, and the note offers him the re-run.
2. Who pays for the PLC-TK-4 resample? The note asks for one but doesn't mention cost.
3. Are you happy leaving *Geobacter* off the sulfide makers? I treated it as an iron reducer. Counting it would put 31-MP08.0 up 12x in that group; it wouldn't change the April list.
4. Do you want to reissue the October report?

**For Teresa:** The script runs cleanly for Chocolate Bayou. CB-INJ-A and CB-TK-11 both rose more than tenfold in sulfate reducers from December to February. She should add any client tag changes to `tap_tags.csv` before each run.

**For the bench:**
- Several undiluted wells read above the top standard and should be re-run at 1:10. They are flagged in the CSV.
- Extraction blanks were only run on the total bacteria assay.

The SOP sets no cutoffs for inhibited wells, blanks or warm bottles, so I chose them; they're in the readme. I dated the note March 20.

Files are in output/:
- Note_to_Larry_Harvey.docx
- PBM_Q3-25_to_Q1-26.csv
- PBM_THPS_slug_Jan-2026.csv
- tap_counts.py
- bug_list.csv
- tap_tags.csv
- README.md
