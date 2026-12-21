Deborah,

I've built the script, its corrections list, the week 21 to 32 workbook and the chart. Your July table for weeks 21 to 26 matches on every number.

**For Christine on Tuesday**

The week 32 vector index is 0.428, which is **Watch**. That is 2.4 times the five-year mean of 0.176. It peaked in week 30 at 0.554 (Response) and was 0.483 in week 31.

| Level | Sites |
|---|---|
| 3: adulticide consult | Kenilworth Lane Community Farm, Fort Dunmore School Campus (two positive pools each) |
| 2: larvicide and source check | Holly Lane Cemetery, St. Verena, Langley Run, Monastery Court, Poplar Bend, River Terrace* |
| 1: routine | South Dock Boatyard, Oxon Meadow Park |

- ***River Terrace:** its gravid trap was found overturned in week 32. It has no density, and its level comes from pools alone.
- **Holly Lane:** it is level 2 on mosquito numbers only (67 per gravid trap-night), with no positive pools. One pool of 21 from week 31 was never tested because the tube cracked. A positive there would still have left it at level 2.
- **The week 32 index leans on one pool:** a single positive *Culex salinarius* pool from River Terrace adds 0.093 of the 0.428. Only 31 of that species were tested, so its infection rate is very uncertain. The level would be Watch without it.

**Corrections to confirm with Nadia and Mason**
- **HCL-B-0804** on the bench sheet is read as HLC-B-0804. The site letters were swapped, and the lab pool matches.
- **Oxon Meadow's two July 16 collections** are read as July 17, on both the bench sheet and the lab results. The storm delayed pickup, and the vials were already labeled 0716.

The late tablet syncs also changed two traps from OK to failed: the Holly Lane light trap (July 14) and the Langley Run gravid trap (August 4). As the SOP says, they are out of abundance but their pools still count. The Data notes tab lists every change and exclusion.

**Running it on Thursdays**

Keep the script, the corrections list and the exports in one folder, then run `python east_grounds_weekly.py --week 33`. If a record doesn't join, it stops, names the record and writes nothing until a line is added to the corrections list. If lab pools look missing or an issued number has moved, it warns you but still finishes. I tested it on altered copies of the data, including a mock week 33.

I added Action and Basis columns to Site status so you can see why each site has its level. I also drew the Watch and Response lines on the chart.

Files are in output/:
- east_grounds_weekly.py
- corrections.csv
- East_Grounds_season_2026_wk21-32.xlsx
- East_Grounds_vector_index_2026_wk32.png
