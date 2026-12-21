Dear Luz,

The correction meets your grant's 10 cm target on both islands. Vegetated RMSE, judged on shots the correction hadn't seen, is now 5.0 cm on Pettit and 5.6 cm on Long Tom.

| DEM minus RTK | Vegetated shots | Mean error, before → after | RMSE, before → after |
|---|---|---|---|
| Pettit Hassock | 124 | 22.5 → 0.0 cm | 26.0 → 5.0 cm |
| Long Tom Hassock | 101 | 24.8 → 0.1 cm | 28.4 → 5.6 cm |

Each of the six plant types passes on its own too; the worst is 6.4 cm, for common reed on Pettit. As a further check, I fitted the correction on one island and tried it on the other, and it still held to about 5 cm.

- **Left alone:** nothing outside the marsh limit changed, and neither did the empty water cells. Bare mud moved by less than a tenth of a millimeter on average.
- **How the shots were judged:** I held shots out in 30 m squares, so near neighbors couldn't help each other.
- **Shots left out:** I followed Carlos's quality rule and left out repeat shots, so no spot counts twice.
- **Sea lettuce:** it looks green in the photo but lies flat, so the routine learns to leave it alone. It has its own row in the table and isn't in the vegetated total, because counting it would flatter the result.

**Before you set grades**
- **Use averages over a planting area, not single cells.** Of the 225 vegetated shots, 15 still missed by more than 10 cm, the worst by 17 cm.
- **Saltmeadow cordgrass comes out slightly low**, by 2.6 cm on Pettit and 1.5 cm on Long Tom.
- **The lowest cordgrass at the marsh edge is the least certain.** Only five shots test it, all on Long Tom.
- **Some creek-bank mud still reads high.** Three mud shots on Long Tom are 12 to 17 cm high, and I left them because you asked for mud not to move.

**For Glenda next fall:** each new island needs its own shots. The routine stops if there are fewer than 30 usable vegetated ones. Please aim for 10 or more in each plant type, at least 5 on sea lettuce where it grows, and a few in the lowest grass. The README has the command to type and a checklist.

I ran it only on the two 2026 islands, with current versions of the Python packages. A quick run on Pettit on Glenda's own computer before the fall flights would be worthwhile.

Warmly,

Files are in output/:
- correct_marsh_dem.py
- README.md
- PET_2026_lidar_dem_1m_vegcorrected.tif
- LTM_2026_lidar_dem_1m_vegcorrected.tif
- PET_accuracy.csv
- LTM_accuracy.csv
