Elizabeth,

Version 3.0 of `basin_status.py` is ready, with all eight items in CR-2026-11 built and nothing else.

**September 30 status, 2,227 active basins**

| Status | Basins |
|---|---|
| CURRENT | 1,734 |
| DUE | 384 |
| OVERDUE | 79 |
| NEVER | 30 |

I recalculated the September 30 columns with separate code, and every value agreed. Another 88 records could not be used and are in the unmatched file: 57 NO_BASIN, 16 NO_GPS, 12 LOW_ACC and 3 BAD_PROD.

**Run time at 2027 volume:** about 8 seconds for 84,000 made-up basins and 250,000 made-up Field Maps records. That was on one 2.1 GHz server core, not an office PC.

**July 14 check:** 88 values changed in 46 basins, and all of them trace to the two items.
- **Item 3:** 52 values in 14 basins.
- **Item 4:** 36 values in 32 basins.

**To run it:** `python basin_status.py --config basin_status.ini --asof 2026-09-30`. All paths are relative. I added unchanged copies of the inventory, product and treatment files so the folder runs by itself.

**For Keith**
- CURRENT means covered on September 30, not in spring. Of the 1,734, 1,562 run out in October 2026 and 172 (Natular XRT) last until late March 2027.
- Three Ward 10 treatments were entered as product OTHER, so they don't count. CB-105027 shows OVERDUE although a crew recorded an OTHER product there on September 24.
- Eight Field Maps treatments were submitted 124 to 496 ft from the basin tapped. They count, as the CR says. If the tap was wrong, CB-104684 would be OVERDUE and CB-105955 would be DUE; both now show CURRENT.

**Before the January install**
- I ran it on Python 3.13. On 3.11 I could only confirm that it compiles, because the libraries weren't available there. Please do one test run on GISAPP02.
- Handheld records have no time of day. If a basin has a handheld and a Field Maps record on the same date, the Field Maps one is treated as the later. This doesn't occur in the 2026 data.
- The change log entry is dated December 14 with Austin's initials. The run log shows December 11 because that is what my machine's clock reads.

Files are in output/:
- basin_status.py
- basin_status.ini
- compare_20260714.csv
- out/basin_status_20260930.csv
- out/unmatched_20260930.csv
- out/basin_status.log
- catch_basins.csv
- products.csv
- treatments_handheld_2026.csv
- fieldmaps_ward10_2026-09.geojson
