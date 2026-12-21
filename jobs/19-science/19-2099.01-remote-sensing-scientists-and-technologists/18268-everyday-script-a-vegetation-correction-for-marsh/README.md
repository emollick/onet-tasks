# Script a vegetation correction for marsh lidar

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Scientists and Technologists](../README.md) › everyday assignment for O\*NET task 18268

> **O\*NET task:** Develop automated routines to correct for the presence of image distorting artifacts, such as ground vegetation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a reusable Python routine that removes plant-height bias from marsh lidar elevation grids, then deliver two corrected islands and a table proving the accuracy. |
|:---|:---|
| Employer (invented) | Corlears Marine Engineering, D.P.C., New York, NY |
| To hand over | Python script with README, two corrected elevation GeoTIFFs, and accuracy tables (CSV) |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 26) |
| Left for a person after the AI | **1 hour 40 minutes**, so 93.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 85 minutes, 1 hour 40 minutes, 1 hour 42 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Luz Fisher, Broad Channel Marsh Trust  
> **To:** Victoria Ivanova <victoria.ivanova@corlearsmarine.com>, Corlears Marine Engineering, D.P.C., New York  
> **Cc:** Glenda Martinez  
> **Date:** Tuesday, November 17, 2026  
> **Subject:** Taking the grass out of our lidar
>
> Dear Victoria,
>
> It was lovely to see you at the Broad Channel open house, and thank you again for offering to take this on.
>
> As we discussed, the bare-earth lidar for our two marsh islands isn't really bare earth. The laser rarely gets through the cordgrass, so the DEM reads too high wherever there are plants, by a foot or more in places. We can't set planting grades from that.
>
> Could you write us a Python routine that corrects the DEM for the vegetation? It should use the infrared photo and our RTK shots, and run from the command line on one island at a time. We fly seven more islands next fall, each with its own photo, shots and marsh limit in the same formats, and Glenda will run it on those herself. She has Python 3 with numpy, scipy, pandas, scikit-learn and Pillow, and no GDAL or ArcGIS.
>
> Our state grant asks for a vertical RMSE of 10 cm or better across the vegetated marsh, judged on shots the correction hasn't seen. Please leave everything outside the marsh limit exactly as it is, along with the empty water cells. Bare mud already reads about right and shouldn't move noticeably.
>
> What I'd love to have by Tuesday, December 1:
>
> - the routine (.py), with a short README (.md) so Glenda can run it
> - the corrected DEM for Pettit Hassock and for Long Tom Hassock, as GeoTIFFs that line up with the originals
> - an accuracy table (.csv) that the routine writes for each island: number of shots, mean error and RMSE before and after, by cover type and for all the vegetated shots together. This goes straight into our grant report.
>
> Carlos's notes explain the files. The whole crew is excited to see what's under all that grass!
>
> Warmly,  
> Luz
>
> Luz Fisher  
> Restoration Director, Broad Channel Marsh Trust

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026\_rtk\_survey\_points.csv](inputs/2026_rtk_survey_points.csv) · CSV table, 28 KB
- [2026\_survey\_data\_notes.docx](inputs/2026_survey_data_notes.docx) · Word document, 38 KB
- [LTM\_2026\_lidar\_dem\_1m.tif](inputs/LTM_2026_lidar_dem_1m.tif) · picture, 156 KB
- [LTM\_2026\_ortho\_cir\_1m.tif](inputs/LTM_2026_ortho_cir_1m.tif) · picture, 279 KB
- [PET\_2026\_lidar\_dem\_1m.tif](inputs/PET_2026_lidar_dem_1m.tif) · picture, 192 KB
- [PET\_2026\_ortho\_cir\_1m.tif](inputs/PET_2026_ortho_cir_1m.tif) · picture, 344 KB
- [marsh\_limits\_2026.geojson](inputs/marsh_limits_2026.geojson) · map data, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [correct\_marsh\_dem.py](output/correct_marsh_dem.py) · Python code, 18 KB
- [LTM\_2026\_lidar\_dem\_1m\_vegcorrected.tif](output/LTM_2026_lidar_dem_1m_vegcorrected.tif) · picture, 532 KB
- [LTM\_accuracy.csv](output/LTM_accuracy.csv) · CSV table, 1 KB
- [PET\_2026\_lidar\_dem\_1m\_vegcorrected.tif](output/PET_2026_lidar_dem_1m_vegcorrected.tif) · picture, 647 KB
- [PET\_accuracy.csv](output/PET_accuracy.csv) · CSV table, 1 KB
- [README.md](output/README.md) · text, 5 KB

LTM\_2026\_lidar\_dem\_1m\_vegcorrected.tif (map data without colors of its own, shown here in gray):

<a href="preview/1.webp"><img src="preview/1.webp" alt="LTM_2026_lidar_dem_1m_vegcorrected.tif, page 1" width="420"></a>

PET\_2026\_lidar\_dem\_1m\_vegcorrected.tif (map data without colors of its own, shown here in gray):

<a href="preview/2.webp"><img src="preview/2.webp" alt="PET_2026_lidar_dem_1m_vegcorrected.tif, page 1" width="420"></a>

Covering note. The graders had it too.

> Dear Luz,
>
> The correction meets your grant's 10 cm target on both islands. Vegetated RMSE, judged on shots the correction hadn't seen, is now 5.0 cm on Pettit and 5.6 cm on Long Tom.
>
> | DEM minus RTK | Vegetated shots | Mean error, before → after | RMSE, before → after |
> |---|---|---|---|
> | Pettit Hassock | 124 | 22.5 → 0.0 cm | 26.0 → 5.0 cm |
> | Long Tom Hassock | 101 | 24.8 → 0.1 cm | 28.4 → 5.6 cm |
>
> Each of the six plant types passes on its own too; the worst is 6.4 cm, for common reed on Pettit. As a further check, I fitted the correction on one island and tried it on the other, and it still held to about 5 cm.
>
> - **Left alone:** nothing outside the marsh limit changed, and neither did the empty water cells. Bare mud moved by less than a tenth of a millimeter on average.
> - **How the shots were judged:** I held shots out in 30 m squares, so near neighbors couldn't help each other.
> - **Shots left out:** I followed Carlos's quality rule and left out repeat shots, so no spot counts twice.
> - **Sea lettuce:** it looks green in the photo but lies flat, so the routine learns to leave it alone. It has its own row in the table and isn't in the vegetated total, because counting it would flatter the result.
>
> **Before you set grades**
> - **Use averages over a planting area, not single cells.** Of the 225 vegetated shots, 15 still missed by more than 10 cm, the worst by 17 cm.
> - **Saltmeadow cordgrass comes out slightly low**, by 2.6 cm on Pettit and 1.5 cm on Long Tom.
> - **The lowest cordgrass at the marsh edge is the least certain.** Only five shots test it, all on Long Tom.
> - **Some creek-bank mud still reads high.** Three mud shots on Long Tom are 12 to 17 cm high, and I left them because you asked for mud not to move.
>
> **For Glenda next fall:** each new island needs its own shots. The routine stops if there are fewer than 30 usable vegetated ones. Please aim for 10 or more in each plant type, at least 5 on sea lettuce where it grows, and a few in the lowest grass. The README has the command to type and a checklist.
>
> I ran it only on the two 2026 islands, with current versions of the Python packages. A quick run on Pettit on Glenda's own computer before the fall flights would be worthwhile.
>
> Warmly,
>
> Files are in output/:
> - correct_marsh_dem.py
> - README.md
> - PET_2026_lidar_dem_1m_vegcorrected.tif
> - LTM_2026_lidar_dem_1m_vegcorrected.tif
> - PET_accuracy.csv
> - LTM_accuracy.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 1 hour 40 minutes | 2 | 0 |
| Without it | 1 hour 40 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The routine runs and reproduces the delivered maps and tables. Error on unseen shots is 5 to 6 cm against a 10 cm target. The weak spot is about 1% of cells, and the README already warns about it.
- **Nothing** (the middle answer). The routine reruns cleanly, reproduces both maps and tables, and beats the 10 cm target at 5 to 6 cm. The under-corrected low grass covers roughly one percent of the marsh, and the README already flags it.
- **Nothing**. The routine runs and reproduces both maps and tables, with errors about half the grant's limit. The understated weakness in sparse low grass affects roughly 1% of the marsh, and the README already flags that zone.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **1 hour 30 minutes**. Tighten the sea lettuce rule so sparse low cordgrass gets its full correction, rerun and check both islands, and state the remaining error and Pettit's missing test shots in the README.
- **1 hour 40 minutes** (counts). Retune the sea lettuce rule, including its stored version, so sparse low grass gets its full correction; rerun and check both islands, then state the remaining error and Pettit's untested ground honestly.
- **2 hours**. Retune the sea lettuce rule so sparse low cordgrass gets its full correction, rerun both islands, check low ground, and state the remaining error and Pettit's missing shots plainly.

**Confirmed mistakes**

Mistakes that matter:

1. The README says the lowest grass may be corrected "a few centimeters short". The sea lettuce rule cancels most of the correction in sparse low cordgrass, so some ground stays 10 cm or more too high on both islands. Pettit has no shots testing this. *(reasoning or advice)*

The verdict: The routine runs, reproduces the delivered maps and tables, and beats the 10 cm target on unseen shots (5.0 and 5.6 cm), leaving off-marsh cells untouched. Its one real fault is understating how much too high the sparse, low-edge grass can remain.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It meets the 10 cm target on properly held-out shots, at 5.0 and 5.6 cm, while leaving sea lettuce, mud and outside cells alone. | It brings vegetated error to about 5 cm on properly held-out shots, while leaving mud, water and everything outside the limit untouched. | It cuts vegetated error to 5–6 cm on spatially held-out shots, spots the sea lettuce trap, and leaves everything outside the marsh untouched. |
| What holds it back | Sparse low cordgrass at the marsh edge is under-corrected, sometimes by 10 cm or more, and the README calls this only a few centimeters. | The sea lettuce rule under-corrects some low, sparse cordgrass by 10 cm or more, and the README plays this down as a few centimeters. | Sparse low cordgrass at the marsh edge can stay 10 cm or more too high, and the README understates this. |
| Why this grade | The routine ran cleanly and reproduced every delivered file. It handles bad shots, repeats and sea lettuce, tests itself honestly, and Glenda can run it. The understated low-grass error touches roughly one percent of marsh cells. | I ran the routine and it reproduced the accuracy figures, well inside the 10 cm target. It handles sea lettuce, bad shots and repeats, and Glenda can run it herself. The understated flaw affects only about 1% of the marsh. | The routine ran cleanly and reproduced every delivered file. It beats the grant's 10 cm target using honest testing, and Glenda can run it herself. The low-grass fault affects only about one percent of marsh cells. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The routine runs, reproduces its accuracy tables and beats the 10 cm target on both islands. Areas outside the marsh are untouched. The weak spot at the low marsh edge is under 1% of cells and is already flagged.
- **Nothing** (the middle answer). I reran it: both tables reproduced, and both islands beat the 10 cm target on unseen shots. The under-corrected edge cells are under 1% of the marsh and flagged as uncertain. A blank cover code stops the run but corrupts nothing.
- **Nothing**. I re-ran it and got identical maps and tables, well inside the 10 cm target. The under-corrected edge grass covers under 1% of cells and is flagged as uncertain. A blank plant-cover cell stops the run visibly, without producing wrong results.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **85 minutes**
  - Change the sea lettuce rule so clearly green low cells get the full grass correction, recheck accuracy, rerun both islands, and update the README and message. (75 minutes)
  - Make the routine treat a blank plant-cover cell as missing, warn which shot was skipped and carry on, then test it with a blanked shot. (10 minutes)
- **1 hour 40 minutes** (counts)
  - Change the sea lettuce rule so clearly green low cells get the full grass correction, then rerun and check both islands and update the elevation files, accuracy tables, README and message. (1 hour 30 minutes)
  - Make the routine treat a blank plant-cover cell as unknown, warn, skip that shot and carry on, then test it with a blanked cell. (10 minutes)
- **1 hour 42 minutes**
  - Change the sea lettuce rule so clearly green low plants get the full correction, check the marsh edge, rerun both islands, and update the maps, tables, README and message. (1 hour 30 minutes)
  - Make the routine treat a blank plant-cover cell as unknown, name the shot in a warning, skip it and carry on, then test with a blanked cell. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The rule that spares sea lettuce also spares some low, clearly green cordgrass along the marsh edge. Several hundred cells stay 5 to 17 cm too high, mostly on Pettit, yet the README says only "a few centimeters short". *(reasoning or advice)*
2. If one shot has a blank plant-cover cell, the routine crashes with a raw Python error under current pandas and writes nothing. It should warn, skip that shot and continue, since Glenda will run new field files herself. *(does not work)*

The verdict: The routine runs, reproduces its files exactly, and honestly brings typical error to 5 to 6 cm, within the 10 cm target. But some low edge grass stays up to 17 cm too high, which the README understates, and a blank cover entry crashes it.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It corrects both islands to about 5 cm on properly held-out shots, while sparing sea lettuce, mud, water and everything outside the marsh limit. | It meets the 10 cm target on both islands, scored honestly on held-out blocks of shots, while leaving mud, sea lettuce and upland alone. | It meets the 10 cm target on both islands using honestly held-out shots, while leaving mud, sea lettuce and off-limit ground alone. |
| What holds it back | Several hundred low cordgrass cells at the marsh edge stay too high, and a blank cover code crashes the routine with a raw error. | Some low cordgrass at the marsh edge stays 5 to 17 cm too high, and the README understates this. | One blank plant-cover cell crashes the routine with a raw error, and some low edge cordgrass stays too high with the README understating it. |
| Why this grade | I reran it and the results reproduced, comfortably beating the 10 cm target with honest testing. It handles the sea lettuce trap and gives Glenda clear instructions. The edge-grass error and blank-cell crash are real but limited. | I reran it and got identical maps and tables, with errors near 5 cm against a 10 cm target. It avoids traps many would miss. The edge-grass error affects under 1% of cells, and the blank-cell crash is easily fixed. | I reran it and got identical maps and tables, about 5 cm error against a 10 cm target. It handles the sea lettuce trap and states limits plainly. The crash and edge errors are real but small and fixable. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran the routine on PET and LTM: both submitted GeoTIFFs and both accuracy CSVs reproduce byte for byte.
- GeoTIFF check: shape, float32 type, origin, 1 m cells, EPSG:6347 and -9999 tag match the originals; empty cells are identical and no cell was raised.
- Shot filtering (FIX, vrms\_m 0.030 or less, repeats, BM/UPL, shots outside the limit) recounted: the README table (148/131 used, 147/125 scored, 124/101 vegetated) is right.
- Held-out scoring: a stricter hold-out with a 30 m buffer around every shot gives 5.1 cm (PET) and 5.7 cm (LTM), so the 5.0 and 5.6 cm figures stand.
- Cross-island claim: the PET fit on LTM gives 5.5 cm and the LTM fit on PET gives 4.8 cm, so 'about 5 cm' holds.
- Message figures: 15 of 225 shots over 10 cm, worst 17 cm, three LTM mud shots 12 to 17 cm high, and mud movement under 0.1 mm on average are all correct.
- Stored sea lettuce rule: refitting on both islands gives -12.14, 16.08, 15.96, as coded; runs with no ULVA shots work and print a warning.
- Other shot files: too few shots stops cleanly; no mud, no reed, a failed original with a good repeat, and an unknown cover code all run properly.
- One blank cover cell, pandas 3.0.5: crashes with a traceback. The same file under pandas 2.1.4 runs with a warning.
- Low cordgrass edge: mapped the sea lettuce weight and measured how much of the correction is withheld below 0.5 m.

Inspector 2:

- Re-ran the routine on both islands with the original inputs: both DEMs and both accuracy tables came back byte-identical to what was handed in.
- Compared the corrected DEMs with the originals: no cell changed outside the marsh limit, inside the spoil-mound hole or in the -9999 cells. Grid, EPSG, no-data value and geotags match.
- Checked the shot counts (FIX and vrms rule, repeats, benchmark and upland shots, mud outside the limit): all README counts are right (148/131 used, 147/125 scored, 124/101 vegetated).
- Checked the held-out scoring in 30 m squares: there is no leakage, and the vegetated RMSE of 5.0 cm (Pettit) and 5.6 cm (Long Tom) is confirmed.
- Fitted on one island and scored on the other: 5.5 cm Pettit to Long Tom, 4.8 cm Long Tom to Pettit. The 'about 5 cm' claim holds.
- Checked that 15 of 225 shots miss by over 10 cm, the worst by 17 cm, and that mud shots move less than 0.1 mm on average: all true.
- Refitted the stored sea-lettuce rule from both islands' shots: the coefficients match those in the script.
- Ran new-island cases (new site code, no remarks column, no ULVA shots, 4 ULVA shots, too few vegetated shots): the routine ran or stopped with a clear message as the README says.
- Mapped the sea-lettuce weight over every low, green marsh cell and compared the correction applied with the routine's own grass curve: many low cordgrass cells are left largely uncorrected, mostly on Pettit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Usable shots: applying the notes' rule (FIX and vrms\_m &lt;= 0.030) rejects 6 of 163 non-benchmark shots at PET and 6 of 143 at LTM, leaving 157 and 137. Of these, 153 (PET) and 132 (LTM) fall inside the marsh limit; benchmark rows are not used for fitting.
   - The work **agrees**
2. Before correction, vegetated shots inside the limit (cover not MUD, ULVA, UPL or BM; DEM cell containing the shot minus RTK): PET n=128, mean error +0.222 m, RMSE 0.257 m; LTM n=106, mean error +0.250 m, RMSE 0.285 m. Bilinear sampling changes these only slightly. Dropping repeat shots gives n=124 and n=101.
   - The work **agrees**
3. Before-correction mean error by cover, PET / LTM, in m: SPAL-T 0.311 / 0.309, SPAL-S 0.149 / 0.151, SPPA 0.182 / 0.198, DISP 0.145 / 0.146, SALI 0.059 / 0.071, PHAU 0.473 / 0.496, MUD 0.028 / 0.030, ULVA 0.026 / 0.007.
   - The work **agrees**
4. The 10 cm grant limit is met on unseen shots. Ten-fold cross-validation with repeats kept in the same fold gives vegetated RMSE of about 0.05 m (PET) and 0.06 m (LTM) using NDVI plus raw DEM height, and about 0.07 and 0.08 m using NDVI alone; mean error falls to within about 1 cm of zero. Accuracy scored on the fitting shots is not a valid result.
   - The work **agrees**
5. NDVI = (band 1 - band 2)/(band 1 + band 2) of the color-infrared photo. Plant height and cover percent exist only at the shots, so they cannot drive a wall-to-wall correction.
   - The work **agrees**
6. Cells that must be identical to the input: all -9999 cells (74,432 in PET, 62,291 in LTM) and every cell outside the marsh limit, including the spoil mound in the polygon hole. About 82,600 PET cells and 66,600 LTM cells are inside the limit with data and are open to correction.
   - The work **agrees**
7. Output grids match the originals: PET 460 columns x 360 rows, upper-left corner 598639 E, 4496834 N; LTM 400 x 340, upper-left 600221 E, 4497766 N; 1 m cells, EPSG:6347, 32-bit float, nodata -9999, GeoTIFF tags retained.
   - The work **agrees**
8. Corrections lower the surface by roughly 0.19 to 0.23 m on average over vegetated cells, most in common reed (about 0.45 to 0.5 m) and tall cordgrass (about 0.3 m). Bare mud (NDVI near 0.05) should move by no more than a few centimeters, and sea lettuce on the low flats, which is green but has almost no height error, should not be cut as if it were cordgrass.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
