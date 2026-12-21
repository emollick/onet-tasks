Kwame,

The TS-41 is filled in on all four tabs, and the point file is ready for the data collectors. Both are ready for Janice, except for the computed-by name. I worked to TSS-04 Section 4 throughout, and all 42 vectors went in with none rejected.

| Run | Held | Degrees of freedom | Reference variance | Scalar |
|---|---|---|---|---|
| A | LKTQ | 78 | 7.866 | 1.000 |
| B | Three CORS | 84 | 1.072 | 7.866 |
| C | J 352, K 297, D 354 | 84 | 1.013 | 7.866 |

**New marks:** At 95 percent, the largest values are 0.004 m horizontal, 0.007 m ellipsoid height and 0.006 m NAVD 88. These come from the adjustment only, as 4.5 requires. They leave out GEOID18 error, which is about 0.02 to 0.026 m on your geoid printout. Juan and Linh should know that before quoting the heights as absolute.

**Held bench marks:** All three agree with Run B (ellipsoid height minus N) within 5 mm, so your choice of holds looks sound.

**W 312:** It comes out at 21.407 m against 21.458 m published, so it is **0.051 m (0.17 ft) low**.
- The two sessions agree within 1 mm. But both used the same short-tripod height, so they would not catch a wrong HI.
- The number is vertical only. The published horizontal position is scaled from a map, so there is nothing to measure sideways movement against.
- I marked it CHECK and added "DO NOT USE for vertical control" in Remarks. The csv carries today's height, 70.23 ft, not the published 70.40.

**Before it goes out**
1. **Computed by:** I left the name blank and dated it 12 Jan 2026. Please have the name filled in before Janice signs. Her PSM line is blank.
2. **Floyd's crew:** The csv is SPCS 83 Florida North grid, in US survey feet, with no header. Set the collectors to US survey feet. International feet would shift eastings by about 4 ft and northings by about 1 ft. Ground distances for the pairs are on the Pairs tab.

**Choices I made**
- I held the CORS at their published latitude, longitude and ellipsoid height. The sheet XYZ values differ by less than 1 mm from rounding.
- D 354 uses N = -27.711 from your GEOID18 file. Its datasheet shows -27.712.

Files are in output/:
- LTW_TS-41.xlsx
- LTW_PNEZD.csv
