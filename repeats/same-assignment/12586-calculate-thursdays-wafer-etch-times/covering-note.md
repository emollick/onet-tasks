The etch times for Thursday are in one workbook. Print only the first three tabs; each is one page for Helen. Dmitri's working is on the last two tabs, with the readings and live formulas.

| Run | Times | Expected result | Stays out |
|---|---|---|---|
| 1. 2604-17 finish, K1 | 37.5 to 42.5 min, 10 wafers | 21.9 to 22.3 µm average | W09 and W07 |
| 2. 2604-21 finish, K1 | 60.5 to 65.5 min for 11 wafers, 153.5 min for W02 | 47.7 to 49.2 µm average | None |
| 3. 2605-03, BOE then K2 | BOE 6 min 45 s, KOH 297 min (4 h 57 min) | About 63 to 71 µm left | None |

**On the pages for Helen**
- **2604-17 W09:** it is wedged 5.0 µm across and the limits are 4.0 µm apart, so no time works. It gets tagged HOLD ENG, with its five readings on the page.
- **2604-17 W07:** it cracked on unload and is scrap.
- **2604-21 W05:** its W site is thin, so it is timed to the midpoint of its thinnest and thickest sites, as the work instruction says. It finishes at 49.2 µm average, with every site inside limits.

**For Dmitri to check tonight**
1. **2604-21 W02:** it came out of the first etch at 180 min and still has 218 µm. The work instruction gives no reason to hold it, so it goes in with the lot and stays in 88 min after the others. That ties up K1 for just over 2½ hours. If you'd rather not run it, leave it out; the other times don't change.
2. **2604-21 rate:** I corrected for the cool stretch reading by reading from the chart, which gives 1.108 µm/min at 80 °C. 2604-17 gives 1.109 on the same mix. Using the average bath temperature (78.4 °C) instead would make the times about half a minute shorter, or about a minute for W02.
3. **2605-03 first etch:** I read "leave 40 µm for the finish etch" as 40 µm still to remove above the 22 µm target, not 40 µm of silicon left. Past ST-15 runs in the log match that. The K2 rate is from Tuesday's coupons, because no product has run on that mix yet.

Files are in output:
- etch_times_0514.xlsx
