The 3.4.2 zip is ready for Luis and the June report is ready for Laura. Before the zip goes to Luis, I need your decision on the bucket allowance, and he needs the three steps below.

**Your decision: is 300 g enough for the big bucket at station 1?**
- I kept 300 g as you asked, so the Veldran's largest load is 5,900 g. But Luis's capture shows the big bucket at 684.20 g, and the Veldran counts the bucket toward its 6,200 g capacity.
- In that bucket, any load over about 5,525 g reads over range, and the station waits without taking it.
- Run against station 1's lots since January, that would have hit 92 loads on 84 lots, about three lots a week. Tuesday's lot 26-02514 is one, with 5,820 g of sequestrant.
- **My recommendation:** in `scales.py`, under CB6200, change `CAPACITY_G = 6200.0` to `5800.0`. That caps loads at 5,500 g, splits those few in two and leaves room 2 alone. I tested the change but left it out of the zip.

**For Luis on Friday**
1. **Set station 1 in the live database.** He only set it in his copy. Without this, station 1 will never take a weight. Don't copy his database over theirs. After copying the new files in, run this from the folder with the live `weighlog.db`:
   `python -c "import sqlite3; d=sqlite3.connect('weighlog.db'); d.execute('UPDATE stations SET balance=? WHERE station_no=1',('CB6200',)); d.commit()"`
2. **Check room 2 for part-done lots too, not just station 1.** If load 1 of a split was weighed on 3.4.1, the new version asks for an even half as load 2. On 26-02517, the dispersant would come to 5,760 g instead of 3,920 g. Finish any started split before copying.
3. **Reprint tickets** for open lots, and update every PC that runs BatchWeigh, including the office one.

**What changed**
- **#229 Veldran:** Replaying Luis's capture gives all seven weights he wrote down, including the one in kg. Each station now uses its own balance's name, capacity and port settings.
- **#221 Splits:** Loads are even, the fewest that fit, and add up exactly. Room 2 tickets are otherwise unchanged apart from the version number.
- **#224 Voids:** June SK-009 drops from 123.452 to 110.732 kg, matching Laura's "a bit under 111". The June total goes from 5,781.555 to 5,600.582 kg, and cost from 34,649.75 to 33,653.55. Columns are unchanged.
- **#226 Speed:** June takes well under a second here, against 11 seconds before. January through July match the old method exactly, apart from the voids.

I also added a few checks to `check_batchweigh.py`, and they all pass. The HISTORY entry is dated July 15 with Ravi's initials.

**Not tested:** I had no real serial port, Windows PC or Python 3.8 here. The live weighing test used a simulated port, so Luis should weigh one lot on each station before first shift and keep the 3.4.1 files handy.

Files are in output/:
- batchweigh-3.4.2.zip
- usage_2026-06.csv
