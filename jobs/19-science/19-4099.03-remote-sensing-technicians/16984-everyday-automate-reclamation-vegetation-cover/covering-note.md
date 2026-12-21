Ms. Cook,

The routine is finished and reproduces Mr. Silva's August workbook exactly: every parcel figure, status and patch matches. I then ran November. Both workbooks and class rasters are ready.

**Before Mr. Mensah sends the crew out,** two parcels on the November patch list need a decision. The routine lists them because GS-14 says to, and the patch sheet does not show parcel status.
- **R12 (one patch, 2.93 ac):** This is nearly the whole parcel. It was seeded on September 23, so bare ground is expected and its status is NEW. I suggest holding the crew off it.
- **R13 (two patches):** Only 65.9% of it could be classified, mostly because the maps have no data in its southeast part. Its status is RE-FLY, and there may be bare patches the flight did not capture.

**November results**

| Status | Parcels |
|---|---|
| MEETS | R02, R06, R08 |
| SPOT REPAIR | R05, R09, R10 |
| BELOW | R03, R04, R07, R11 |
| NEW | R12 |
| RE-FLY | R13 |

- **Site total:** Cover is 65.3% over 46.90 reportable acres, with 25 bare patches listed.
- **R01:** It is not in the November workbook because its bond was released on October 6.
- **R04 and R07:** Both have passed an age step since August, so their targets rose, from 70 to 85% and from 50 to 70%. Each would have met its earlier target.

**For you and Ms. James**
- **Parcels that run past the map edge:** GS-14 does not cover this. The routine ignores up to 1% of a parcel, which matches how R01 came out in August. Above that, the missing pixels count as Unclassified. Ms. James should confirm the 1% limit, which is in the settings file.
- **"Processed by" line:** I left the name and date off both workbooks. Whoever signs for them can rerun with `--by "Name"` and `--overwrite`.
- **August file name:** My August workbook has the same file name as Mr. Silva's, so please keep them in separate folders.

If a flight fails the section 3.1 check, the routine gives every reason and writes nothing. I tested this with missing, damaged and mismatched maps. I ran everything on Linux with Python 3.13, not on one of your workstations, so Mr. Silva should repeat the August comparison there first (step 5 of the instructions).

Files are in output/:
- gs14_cover.py
- gs14_settings.toml
- README.txt
- SVB_20260813_cover.xlsx
- SVB_20260813_class.tif
- SVB_20261112_cover.xlsx
- SVB_20261112_class.tif
