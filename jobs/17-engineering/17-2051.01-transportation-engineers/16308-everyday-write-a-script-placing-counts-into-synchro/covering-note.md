Ms. Haddad,

The script, the AM and PM Synchro files, and the peak summary workbook are ready. Please look at the Link Check results below before you forward the two Synchro files.

All five raw counts agree with their printed totals. I recalculated every value in the two Synchro files separately, and they all matched. In the client's file, only the five DP-07 records at our five nodes changed.

| Group | AM peak hour | PM peak hour |
|---|---|---|
| A: Harlow, Tanglebrush, Ridgepole, Old Lockridge | 7:30–8:30 | 5:00–6:00 |
| B: Quarry Bend | 7:15–8:15 | 4:15–5:15 |

**Link Check: three of twelve rows are marked CHECK**

| Link | Period | Departing | Arriving | Difference |
|---|---|---|---|---|
| Ridgepole to Old Lockridge, EB | AM | 1,190 | 941 | −20.9% |
| Tanglebrush to Harlow, WB | AM | 745 | 642 | −13.8% |
| Ridgepole to Old Lockridge, EB | PM | 835 | 921 | +10.3% |

- **Ridgepole to Old Lockridge, AM:** This is the one to resolve first. Eastbound arrivals are short in all eight AM intervals. A driveway between the two intersections could explain it, and so could a keying error on the board. The files cannot settle which, so someone who knows the site should look.
- **Ridgepole to Old Lockridge, PM:** This one is marginal. The board keyed U-turns as lefts, so they are missing from the departing count. Three westbound U-turns in the hour would bring it under 10 percent.

**Points to pass on to Ms. Rogers**
- **Ridgepole (node 16):** Bicycles were not recorded. The zeros there are her original values, not counts.
- **Sendero Plaza driveway (node 24):** We did not count it. Her original volumes are unchanged and are the same in both files.

**For Ms. Gomez**
- The run instructions are at the top of the script. She types one line with the site index and the client's file, and no editing is needed between jobs.
- If an input is wrong, the script stops with a plain message and writes nothing. I tested this with altered counts, missing files, and wrong approach names and nodes.
- DP-07 does not cover a movement that is in the client's network but not in our count. I made the script stop there, so that an old client volume is not sent out as ours.

I tested the script on Python 3.11, but not on an office Windows machine, and I have not read the files into Synchro. I suggest Ms. Gomez run this job once on her own computer before the next request.

Files are in /work/output:
- dp07_synchro_volumes.py
- 26-118_AM.csv
- 26-118_PM.csv
- 26-118_peak_summary.xlsx

Keoni
