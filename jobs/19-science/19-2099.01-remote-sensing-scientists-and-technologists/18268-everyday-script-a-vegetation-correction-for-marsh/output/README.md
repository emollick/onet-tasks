# Marsh DEM vegetation correction

`correct_marsh_dem.py` lowers a lidar DEM where plants kept the laser off the ground. It works on one island per run, using that island's infrared photo, RTK shots and marsh limit.

## Running it

You need Python 3 with numpy, scipy, pandas, scikit-learn and Pillow. Each run takes a few seconds.

Put the script and the data files in one folder, open a terminal there, and type this on one line:

```
python correct_marsh_dem.py --site PET --dem PET_2026_lidar_dem_1m.tif --ortho PET_2026_ortho_cir_1m.tif --shots 2026_rtk_survey_points.csv --limit marsh_limits_2026.geojson --outdir results
```

For Long Tom, change `PET` to `LTM` in all three places. If `python` is not recognized, try `python3` (Mac, Linux) or `py` (Windows).

| Option | What to give it |
|---|---|
| `--site` | Island code, as written in the `site` column of the shots and the `site` attribute of the marsh limit |
| `--dem` | Lidar DEM |
| `--ortho` | Color-infrared photo on the same grid as the DEM |
| `--shots` | RTK shots. One file can hold several islands |
| `--limit` | Marsh limit. One file can hold several islands |
| `--outdir` | Folder for the results. It is created if needed, and earlier results with the same names are replaced |
| `--shot-list` | Optional. Also writes `<site>_shots.csv`: every shot, whether it was used and why not, and its error before and after |

## What you get

**`<DEM name>_vegcorrected.tif`** has the same grid, coordinates and -9999 empty cells as the original. Cells outside the marsh limit, including the spoil mound, are copied unchanged.

**`<site>_accuracy.csv`** is the table for the grant report. Errors are DEM minus RTK, in centimeters, so a positive number means the DEM reads too high.

- `ALL_VEG` is the line to compare with the 10 cm target. It covers the six rooted plant types. Sea lettuce and bare mud have their own rows and are not in it.
- The "after" figures are on shots the correction had not seen. The island is cut into 30 m squares, and each square's shots are scored by a fit made without them. The delivered DEM is then fitted with every usable shot, so if you sample it at the shots you will get slightly smaller errors than the table shows.

## Which shots count

| | Pettit | Long Tom |
|---|---|---|
| Shots in the file | 169 | 147 |
| Benchmark checks and upland shrub | 9 | 5 |
| Not FIX, or `vrms_m` over 0.030 | 6 | 5 |
| Repeats of a shot already used | 6 | 6 |
| **Used to fit** | **148** | **131** |
| Bare mud outside the marsh limit, not scored | 1 | 6 |
| **Scored in the table** | **147** | **125** |
| of which vegetated | 124 | 101 |

Repeats are left out because they would count the same spot twice. If the original shot fails the quality rule and its repeat passes, the repeat is used.

## How it works

1. Greenness (NDVI) is calculated from the near-infrared and red bands, with light smoothing.
2. At each shot, the DEM minus the RTK height shows how much too high the DEM reads. A curve is fitted to that error against NDVI. It starts at zero for bare ground and can only rise.
3. Sea lettuce looks green but lies flat, so it must not be lowered like grass. The routine learns from the ULVA shots to recognize it by its moderate NDVI and low elevation.
4. The correction is subtracted inside the marsh limit only.

Both islands gave nearly the same curve:

| NDVI | 0.10 or less | 0.30 | 0.45 | 0.55 | 0.65 | 0.75 or more |
|---|---|---|---|---|---|---|
| Pettit, lowered by | 0 cm | 6 cm | 15 cm | 21 cm | 34 cm | 52 cm |
| Long Tom, lowered by | 0 cm | 7 cm | 15 cm | 21 cm | 36 cm | 52 cm |

## For the new islands

- **Shots:** the routine stops if an island has fewer than 30 usable vegetated shots. Aim for at least 10 in each plant type, spread over the island. It uses the same column names and cover codes as 2026.
- **Sea lettuce:** take at least 5 ULVA shots wherever it is present. With fewer than 4 usable ones, the routine falls back on a rule learned from the 2026 islands and prints a warning.
- **Low cordgrass:** take some shots in the lowest grass at the marsh edge. That is where grass and sea lettuce are hardest to tell apart.
- **Photo:** ask the vendor for the same product as 2026: near infrared, red, green, in surface reflectance, averaged to the DEM grid, flown with the lidar.
- **Read the last lines on screen.** They say whether the vegetated RMSE meets 10 cm. A line starting `WARNING` needs a look; one starting `STOPPED` says what to fix, and no DEM or table was written.

## Limits

- The 5 to 6 cm RMSE is typical error. Individual cells can be off by more: 15 of the 225 vegetated shots missed by over 10 cm, and the worst by 17 cm. Averages over a planting area are safer than single cells.
- Saltmeadow cordgrass comes out slightly low on average (2.6 cm on Pettit, 1.5 cm on Long Tom).
- In the lowest grass, below about 0.5 m in the original DEM, the correction may be a few centimeters short. Only five shots, all on Long Tom, test it there.
- Bare mud is left alone, so its existing error stays. Three creek-bank mud shots on Long Tom read 12 to 17 cm high both before and after.
- There is a step in the corrected DEM at the marsh limit around the spoil mound, because the shrubs inside it are not corrected.
