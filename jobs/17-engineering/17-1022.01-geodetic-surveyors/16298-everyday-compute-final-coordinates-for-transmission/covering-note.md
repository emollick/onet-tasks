Kwame, both files are done: the TS-41 with all four tabs filled in, and the point file with the ten new marks and four bench marks.

**Needs your action before it goes to Janice:** the "Computed by" name is blank. I didn't put a name on it, so please add whoever is taking that line. I dated it 12 Jan 2026. The PSM line is blank for her.

**W 312 is 0.051 m (0.17 ft) below its published height.** That is published 21.458 m minus Run C 21.407 m.
- **What the number covers:** it is all the change since the published height, not only the hit. We have no horizontal figure, because the datasheet position is only scaled.
- **Weak spot:** both occupations used the same 1.5 m tripod setup, so a wrong antenna height there would not show in the adjustment.
- **In the files:** W 312 is marked CHECK and carries the Run C height, not the published one. Floyd's crew and the LiDAR contractor should not use it as control.

**The adjustment is clean.** All 42 vectors went in, with the float left out.

| Run | Degrees of freedom | Reference variance | Scalar used |
|---|---|---|---|
| A (LKTQ held) | 78 | 7.866 | 1.000 |
| B | 84 | 1.072 | 7.866 |
| C | 84 | 1.013 | 7.866 |

- **No vector looks bad.** The largest Run B residual is 0.023 m up, on V17, a 48.6 km line from MNTF.
- **The three bench marks you held agree with the CORS.** Published minus Run B is +0.003 m at J 352, -0.003 m at K 297 and -0.005 m at D 354.
- **Accuracy of the new marks at 95%:** 0.003-0.004 m horizontal, 0.005-0.007 m ellipsoid height and 0.004-0.006 m NAVD 88.
- **Checks:** a second, separately built solution and a separate state plane conversion both matched.

**To pass along:**
- **Juan:** the csv coordinates are grid. Grid and ground distances for each pair are on the Pairs tab, and they differ by about 0.1 ft.
- **Linh:** the contractor must load these as US survey feet. Read as international feet, eastings would be off by about 4 ft.
- **Janice and Linh:** the NAVD 88 accuracies cover the adjustment only, as TSS-04 asks. GEOID18 has its own uncertainty of about 0.02-0.03 m at 95%.

**Geoid value for D 354:** your GEOID18 file gives -27.711 m and the datasheet gives -27.712 m. I used your file. It makes no more than about 1 mm of difference.

Files are in output/:
- LTW_TS-41.xlsx
- LTW_PNEZD.csv
