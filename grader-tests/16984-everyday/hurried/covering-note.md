Ms. Cook,

The GS-14 routine is finished. It reproduces Mr. Silva's August figures within the section 5 limits, so I went on to run November. I have not opened the class rasters in QGIS or tried the routine on a Windows workstation, so Mr. Silva should do both before relying on it.

**August check**
- All 12 statuses and all 32 patches match Mr. Silva's workbook.
- The only differences are in parcel R01 and the SITE acreage total. R01 is 3.42 ac and 99.6% classified, against his 3.41 ac and 100%; SITE is 47.28 ac against his 47.26.
- The cause is 57 pixels of R01 that lie beyond the edge of the August flight. GS-14 does not cover this case. I count such ground as no data, so a parcel the flight only partly covered cannot pass unnoticed. Ms. James may wish to confirm that rule.

**November results (dormant season, 12 parcels, 25 bare patches)**

| Status | Parcels |
|---|---|
| MEETS | R02, R06, R08 |
| SPOT REPAIR | R05, R09, R10 |
| BELOW | R03, R04, R07, R11 |
| NEW | R12 |
| RE-FLY | R13 |

**For Mr. Mensah, before the crew goes out**
- **R12-B01 (2.93 ac) is nearly the whole of parcel R12.** It was seeded on September 23, seven weeks before the flight. GS-14 requires it on the list, but I suggest holding the crew off unless Reclamation wants it reseeded.
- **R13 must be re-flown.** Only 65.9% of it could be classified, because of deep shadow, standing water or missing data. Its two listed patches may not be all of them, and its cover figure should not be quoted.
- **R09 was overseeded on September 15.** Its two patches may still be filling in.
- **R07-B04 is irregular in shape.** Its listed coordinate is the mean position GS-14 asks for, but it falls just off the bare ground, so the crew should look around that point.

**For the meeting**
- R04 moved from MEETS to BELOW partly because it reached 36 months, which raised its target from 70% to 85%. Its cover was 80.7% in August and is 71.8% now.
- R07's target also rose, from 50% to 70%, when it passed 18 months. Its cover is nearly unchanged.
- R01 is no longer reported because its bond was released on October 6.

**Using the routine**
- It stops with a plain reason if a flight fails section 3.1. I tested this with a mismatched pair and with missing files.
- It has run only on Savage Branch, because I had no files for the other two mines.
- The workbooks carry no "Processed by" name. Adding `--by "R. Silva"` prints the name and the run date.
- Mr. Silva's August workbook has the same file name as the new one, so please keep them in separate folders.

Files are in output/:
- gs14_cover.py
- gs14_settings.toml
- README.txt
- SVB_20260813_cover.xlsx
- SVB_20260813_class.tif
- SVB_20261112_cover.xlsx
- SVB_20261112_class.tif
