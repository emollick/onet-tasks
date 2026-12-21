Ms. Olson,

The S02 record and the HP2 ephemeris for 2026 MK7 are ready for Dr. Ramirez to check. S02 agrees with S01 within its uncertainties. The one exception is S01's relative velocity, which is wrong.

| | S01 | S02 |
|---|---|---|
| Closest approach (TT) | 30 Aug .565 ± 0.124 d | 30 Aug .663 ± 0.005 d |
| Distance | 5,814,500 ± 75,200 km | 5,874,700 ± 2,900 km (15.28 lunar distances) |
| Relative velocity | 11.732 km/s (wrong) | 11.684 ± 0.001 km/s |
| H | 19.93 | 19.94 |
| Diameter | 370 m (270 to 610) | 290 m (230 to 350) |
| Orbit class | Amor, potentially hazardous | Unchanged |

**For Mary King**
- **S01 velocity:** Please do not reuse 11.732 km/s, and correct it if it has already been reported. I reproduce it only by using Earth's velocity at 0h on 30 August instead of at closest approach. Done correctly, the S01 orbit gives 11.681 km/s. Section 7 shows the issued value, and the remarks explain it.
- **Size:** The estimate is smaller because Thuy's Sq classification means a more reflective surface. The object's brightness has hardly changed.

**For Dr. Ramirez**
- **Fit:** It uses 74 of the 76 positions, with a reduced chi-square of 0.78.
- **Rejections:** No. 37 (HP2, 8 July) was merged with a star. No. 65 (LVA, 18 July) was poorly guided. Both match Tunde's notes.
- **Check on the software:** I first refitted the June positions alone. That reproduced the S01 orbit, residuals and ephemeris to within rounding, apart from the velocity.

**For Tunde**
- **Pointing:** The 3-sigma uncertainty grows from 0.2 arcsec on 22 July to 12 arcsec on 14 August, well inside the field.
- **Rates:** They hold at 05:00 UTC only and should be refreshed during the night. If held until dawn, they put the pointing off by about 60 arcsec on 14 August.
- **Slow motion:** On 26 to 28 July the object barely moves at 05:00 UTC, so exposures should be spread over an hour or more.

I dated the solution 21 July, because OD-214 starts the ephemeris on the first UTC date after issue. I entered Dr. Moore as preparer and left "Checked by" blank.

Files are in output/:
- 2026MK7_S02_record.xlsx
- 2026MK7_S02_ephemeris.csv
