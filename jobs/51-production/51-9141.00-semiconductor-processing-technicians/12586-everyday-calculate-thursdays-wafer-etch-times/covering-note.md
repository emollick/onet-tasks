William, the etch times workbook is ready for the etch folder. The first three tabs are Helen's bench pages, one printed page per run. The fourth, "Working", has the rates and live formulas for Dmitri. It runs to six pages, so Nancy only needs to print the first three tabs.

| Run | Goes in | Time |
|---|---|---|
| 2604-17 finish, K1 | 10 wafers | First out at 37.5 min, last at 42.5 |
| 2604-21 finish, K1 | 12 wafers | Eleven out between 60.5 and 65.5 min, W02 at 153.5 |
| 2605-03 BOE, then first etch in K2 | 12 wafers | BOE 6 min 45 s, then KOH 297 min (4 h 57 min) |

Expected diaphragms are about 22 µm on 2604-17 and 48 µm on 2604-21, with every site inside limits. 2605-03 should have roughly 63 to 71 µm of silicon left. The wafer-by-wafer figures are on the run pages.

**Helen should know before she starts:**
- **2604-17 W09 stays out, tagged HOLD ENG.** It is wedged by 5.0 µm and the limits are only 4.0 µm wide, so no time works. W07 is already scrap.
- **2604-21 W02 stays in alone for 88 minutes after the rest.** It came out of the first etch at 180 min and still has about 218 µm of silicon. K1 is tied up until it is out.
- **2604-21 W05 will average 49.2 µm, not 48.** Its W site is thin, so I timed it to the midpoint, as the work instruction allows.

**For Dmitri to check tonight:**
- **2604-21 rate:** I corrected for the heater fault from the K1 chart. The 277 min first etch was worth about 255 min at 80 °C, giving 1.108 µm/min. Without the correction, most wafers would finish near 42 µm, below the 45 µm limit. W02's own depth gives 1.112, which agrees.
- **How I averaged it:** The work instruction doesn't say whether to average the rate factor or the temperature. I averaged the factor. The other way takes at most half a minute off the eleven wafers and 1 minute off W02, all still in limits.
- **2605-03 rate:** K2 has a new mix with no product run on it yet, so I used Tuesday's coupon rate, 1.120 µm/min.

"Minutes from dip" means from when the holders are fully under the KOH, not from the HF dip. The pages say so.

Files are in output:
- KOH_etch_times_2026-05-14.xlsx
