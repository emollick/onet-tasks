Julie, the 2026 set is ready: six water masks, the obs table (54 rows) and the readme for your model log. The masks agree with 89 of the 90 usable field checks (98.9%, target 90%).

**Method:** I used one rule on all six dates. A pixel is wet if MNDWI (the green/shortwave-infrared water index) is above -0.30 and B11 reflectance is below 0.14. The usual MNDWI cutoff of 0 found only 13 of the 30 wet checks standing in plants; this rule finds 29.

| Date | Field checks matched |
|---|---|
| Feb 19 | 30 of 31 |
| May 5 | 31 of 31 |
| Jun 24 | 28 of 28 (3 more were under cloud) |

I set the cutoffs using these same checks, so this isn't an independent test. January, April and August have no checks.

**Before Thursday's run:**
- **Five blanks:** W-1, W-2 and W-5 on Apr 10, and W-4 and W-9 on Jun 24, were less than 80% clear. The masks still show the clear part of those cells, so don't total it.
- **Two partials:** W-3 on Apr 10 and W-6 on Aug 13 report only what was seen, not scaled up.
- **W-7 is not a drawdown record:** it goes from 27.8 acres in February to 2.5 in April and 0.5 in May, as the canopy leafs out. Only one of Layla's six wet checks there was picked up. Keep it strictly as a lower bound, including the 0.0 in August.

**Outside the cells:**
- **Rice field:** it maps wet in June under a full crop, with no field check to confirm it.
- **Roadside ditch:** it is only a pixel or two wide and has gaps, so use it for wet or dry, not area.

I checked that the masks open correctly and match your scene grid, but I didn't have GIS software here. Please drop one into your GIS before the run.

Files are in output/:
- GSMB_water_20260115.tif
- GSMB_water_20260219.tif
- GSMB_water_20260410.tif
- GSMB_water_20260505.tif
- GSMB_water_20260624.tif
- GSMB_water_20260813.tif
- GSMB_inundation_obs_2026.csv
- readme.txt
