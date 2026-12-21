Gabriel, Tiffany: `mtrval.py` is done and run on 3/10, and the three output files are with it. It ended with return code 4, the same as the Perl that night, from the same 6 duplicates and 4 unmatched reads.

**3/10, old against new**

| | Old | New |
|---|---|---|
| BILL | 918 | 982 |
| ESTM | 109 | 71 |
| HOLD | 114 | 88 |

**How I checked it:** The Perl reproduces your two old files exactly. I wrote a second, separate version of the logic with each triangle switchable. With all triangles off it matches the old valout, and with all on it matches the new one. I only had Python 3.13 here. The code sticks to 3.9 syntax and the standard library, but run it once on the new server.

**Tiffany, your list**
- It has 177 meters. 70 are estimates where only the usage changed (triangle 1), and 107 changed disposition or reason.
- **Released and held:** 47 of the old holds now bill, and 21 meters that went through are now held. 17 of those 21 are ME, too many estimates in a row, so they need a field visit.
- **The 99,991 kWh bill:** that's account 4107046193. It is now held as NR with zero usage, because the reading slipped from 81352 to 81343 (triangle 5).
- **Other new accounts:** 12 meters with no history still bill unchecked as BILL NH, the largest at 3,539 kWh (4108472779). Triangle 5 only catches readings that go backwards.
- Four rows name two triangles. "1 and 4" means it took both, and "1 or 2" means either alone would have done it. I added a plain-words reason and the expected usage to each row.

**Gabriel, before this goes live**
1. **Degree days:** `hdd_daily.csv` must have the run date's row before CSMV0410 starts, or the job stops with rc 8. It also stops if any day a meter needs is missing. The file starts 11/01/2025, so one active meter last read before 10/31 would stop the whole cycle. The oldest on cycle 07 is 2/06.
2. **Dead meters:** with the minimum difference, a meter showing zero use bills as OK when its expected usage is small. None did on 3/10, but 33 active meters on this cycle are low enough, 32 of them residential gas. Summer gas will have more. Is that what you want, or should zero use always be held? I followed the chart.
3. **Stricter than the Perl:** it also stops with rc 8 if the reads file has no header, or if a master line has fewer than 15 fields.
4. **Don't load the new valout:** it has the same name as the file that ran on 3/10.

Files are in output/:
- mtrval.py
- valout_20260310.dat
- valctl_20260310.txt
- changes_20260310.csv
