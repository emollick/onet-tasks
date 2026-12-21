Jacqueline, the coordinate workbook and point file for Job 2601-014 are ready for your check and signature. The plant combined factor, the mean of CC-101 through CC-104, is **1.00004118**. Ground distance is grid distance divided by this factor.

| Mark | Northing (ft) | Easting (ft) | NAVD 88 (ft) | Method |
|---|---|---|---|---|
| CC-101 | 1,776,656.713 | 6,489,284.385 | 68.477 | Leveled |
| CC-102 | 1,776,602.261 | 6,490,663.370 | 66.939 | Leveled |
| CC-103 | 1,775,282.734 | 6,490,738.581 | 64.595 | Leveled |
| CC-104 | 1,775,380.228 | 6,489,350.683 | 66.097 | Leveled |
| CC-105 | 1,770,970.755 | 6,494,512.150 | 55.57 | GNSS |
| CC-106 | 1,767,000.200 | 6,497,355.380 | 47.00 | GNSS |
| SB 31-14 | 1,777,434.946 | 6,488,451.886 | 71.348 | Published |
| SB 31-22 | 1,774,389.122 | 6,491,597.314 | 63.917 | Published |
| SB 28-09 | 1,765,606.488 | 6,498,842.918 | 57.206 | Published |

**Quality of the work**
- **GNSS:** I adjusted the 35 enabled vectors with V21 left out. The largest 95% uncertainty is 0.019 ft horizontal and 0.030 ft in ellipsoid height.
- **Levels:** The line closes by 0.5 mm (0.0016 ft) in 2.53 km.
- **GNSS heights:** The local correction averages 0.122 ft, and the three benchmarks agree within 0.026 ft. At the four leveled marks, the same method comes within 0.022 ft of the levels.

**Please look at these before you sign**
1. **Field record conflict on January 8.** The forward level run has the rod on CC-101 at 08:39–08:55 and on CC-104 at 10:36–10:51. The GNSS log has antennas over both marks at those times. The January 9 backward run alone gives the same elevations within 0.002 ft, so I kept the results. Ravi should explain the times for the file.
2. **Variance of unit weight is 2.15.** This is above the expected range of 0.71 to 1.34, so the exported covariances are optimistic. I applied the scaling SS-06 requires, and the stated uncertainties include it.
3. **V24 (DR09 to CC-106) has the largest standardized residual, 3.0 in north.** SS-06 sets no rejection limit, so I kept it. Dropping it would move CC-106 by 0.008 ft horizontally and raise its elevation 0.005 ft.

**For Astrid**
- The combined factor fits the plant, not the sewer. From CC-104 to CC-106, about 11,590 ft, it gives a ground distance about 0.05 ft longer than the factors at those two marks.
- CC-105 and CC-106 elevations are good to hundredths only. If the sewer grades are tight, those marks should be leveled.

I dated the computation January 13, 2026, the date of your memo. To change it, edit the date cell at the bottom of the Inputs tab. The signature, name, license and date blocks are blank.

The supporting tabs use live formulas from the field data through to the sheet. A separate computation outside the workbook gave the same coordinates, heights and scale factors.

Files are in output/:
- 2601-014_Coordinates.xlsx
- 2601-014_Points.csv
