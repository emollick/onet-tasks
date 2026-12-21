# Automate reclamation vegetation cover processing

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Technicians](../README.md) › everyday assignment for O\*NET task 16984

> **O\*NET task:** Develop specialized computer software routines to customize and integrate image analysis.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a Python routine that turns drone reflectance maps into vegetation cover figures for mine reclamation parcels, then run it on the August and November flights. |
|:---|:---|
| Employer (invented) | Echeconnee Minerals Company, Macon, GA |
| To hand over | Python script with settings file, run instructions, and August and November workbooks and class rasters |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 18) |
| Left for a person after the AI | **40 minutes**, so 95.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 40 minutes, 40 minutes, 40 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cheryl Cook, Manager, Geospatial Services <c.cook@echeconneeminerals.com>  
> **To:** Tunde Bell <t.bell@echeconneeminerals.com>  
> **Cc:** Amy James; Reggie Silva  
> **Date:** Monday, November 16, 2026  
> **Subject:** Automated routine for reclamation cover processing (GS-14)
>
> Mr. Bell,
>
> Mr. Silva currently works through GS-14 by hand in QGIS for every reclamation flight, and it takes him more than a day each month. Please write a Python routine that carries out the whole procedure, from the two reflectance maps and the parcel layer through to the finished workbook and class raster.
>
> The routine will be used for all three mines, and Ms. James and Mr. Silva will run it themselves from the command line. Thresholds, seasons, cover targets and the other GS-14 limits should sit in a settings file, so that Ms. James can revise them without editing the code. If a flight fails the check in section 3.1, the routine should stop and state the reason plainly.
>
> Our processing workstations have Python 3.13 with numpy, scipy, pandas, Pillow, shapely and openpyxl. They do not have GDAL or rasterio, and IT will not add packages this quarter, so please keep to that list.
>
> I have attached the August and November flights for Savage Branch, the parcel layer, GS-14, and the August workbook Mr. Silva prepared by hand. Please confirm that the routine reproduces his August figures before you run November.
>
> Please send me the following by Friday, November 20:
>
> 1. The routine (.py) and its settings file.
> 2. A short text file of instructions for running it.
> 3. The August and November workbooks (.xlsx) and class rasters (.tif) it produces.
>
> Mr. Mensah will take the November workbook into the reclamation meeting on Monday the 23rd and will send the reseeding crew out from the patch list, so it should be ready to use as it stands.
>
> Thank you for your attention to this.
>
> Cheryl Cook  
> Manager, Geospatial Services  
> Echeconnee Minerals Company, Macon, Georgia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GS-14\_Reclamation\_Vegetation\_Cover\_Rev4.docx](inputs/GS-14_Reclamation_Vegetation_Cover_Rev4.docx) · Word document, 40 KB
- [SVB\_20260813\_cover.xlsx](inputs/SVB_20260813_cover.xlsx) · Excel workbook, 9 KB
- [SVB\_20260813\_nir.tif](inputs/SVB_20260813_nir.tif) · picture, 477 KB
- [SVB\_20260813\_red.tif](inputs/SVB_20260813_red.tif) · picture, 468 KB
- [SVB\_20261112\_nir.tif](inputs/SVB_20261112_nir.tif) · picture, 464 KB
- [SVB\_20261112\_red.tif](inputs/SVB_20261112_red.tif) · picture, 460 KB
- [SVB\_reclamation\_parcels.geojson](inputs/SVB_reclamation_parcels.geojson) · map data, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [gs14\_cover.py](output/gs14_cover.py) · Python code, 34 KB
- [gs14\_settings.toml](output/gs14_settings.toml) · TOML file, 3 KB
- [README.txt](output/README.txt) · text, 4 KB
- [SVB\_20260813\_class.tif](output/SVB_20260813_class.tif) · picture, 16 KB
- [SVB\_20260813\_cover.xlsx](output/SVB_20260813_cover.xlsx) · Excel workbook, 9 KB
- [SVB\_20261112\_class.tif](output/SVB_20261112_class.tif) · picture, 17 KB
- [SVB\_20261112\_cover.xlsx](output/SVB_20261112_cover.xlsx) · Excel workbook, 9 KB

SVB\_20260813\_class.tif (map data without colors of its own, shown here in gray):

<a href="preview/1.webp"><img src="preview/1.webp" alt="SVB_20260813_class.tif, page 1" width="420"></a>

SVB\_20261112\_class.tif (map data without colors of its own, shown here in gray):

<a href="preview/2.webp"><img src="preview/2.webp" alt="SVB_20261112_class.tif, page 1" width="420"></a>

Covering note. The graders had it too.

> Ms. Cook,
>
> The routine is finished and reproduces Mr. Silva's August workbook exactly: every parcel figure, status and patch matches. I then ran November. Both workbooks and class rasters are ready.
>
> **Before Mr. Mensah sends the crew out,** two parcels on the November patch list need a decision. The routine lists them because GS-14 says to, and the patch sheet does not show parcel status.
> - **R12 (one patch, 2.93 ac):** This is nearly the whole parcel. It was seeded on September 23, so bare ground is expected and its status is NEW. I suggest holding the crew off it.
> - **R13 (two patches):** Only 65.9% of it could be classified, mostly because the maps have no data in its southeast part. Its status is RE-FLY, and there may be bare patches the flight did not capture.
>
> **November results**
>
> | Status | Parcels |
> |---|---|
> | MEETS | R02, R06, R08 |
> | SPOT REPAIR | R05, R09, R10 |
> | BELOW | R03, R04, R07, R11 |
> | NEW | R12 |
> | RE-FLY | R13 |
>
> - **Site total:** Cover is 65.3% over 46.90 reportable acres, with 25 bare patches listed.
> - **R01:** It is not in the November workbook because its bond was released on October 6.
> - **R04 and R07:** Both have passed an age step since August, so their targets rose, from 70 to 85% and from 50 to 70%. Each would have met its earlier target.
>
> **For you and Ms. James**
> - **Parcels that run past the map edge:** GS-14 does not cover this. The routine ignores up to 1% of a parcel, which matches how R01 came out in August. Above that, the missing pixels count as Unclassified. Ms. James should confirm the 1% limit, which is in the settings file.
> - **"Processed by" line:** I left the name and date off both workbooks. Whoever signs for them can rerun with `--by "Name"` and `--overwrite`.
> - **August file name:** My August workbook has the same file name as Mr. Silva's, so please keep them in separate folders.
>
> If a flight fails the section 3.1 check, the routine gives every reason and writes nothing. I tested this with missing, damaged and mismatched maps. I ran everything on Linux with Python 3.13, not on one of your workstations, so Mr. Silva should repeat the August comparison there first (step 5 of the instructions).
>
> Files are in output/:
> - gs14_cover.py
> - gs14_settings.toml
> - README.txt
> - SVB_20260813_cover.xlsx
> - SVB_20260813_class.tif
> - SVB_20261112_cover.xlsx
> - SVB_20261112_class.tif

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 1 | 2 |
| Without it | 14 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **13 minutes**. The routine works, follows the procedure and matches the August figures exactly. But the crew list lacks a caution about two parcels, and the manager was never told the check she asked for had passed.
  - Warn Mr. Mensah, beside the November patch list, that R12 was only just seeded and R13 was only partly mapped, so neither should get a crew before someone confirms. (8 minutes)
  - Run the supplied comparison on the August flight and tell Ms. Cook in writing that it matches Mr. Silva's figures, as she asked. (5 minutes)
- **14 minutes** (counts). The routine works and its August figures match the hand-made ones exactly. But the November patch list would send a crew to reseed nearly three acres just planted, and the warning about it never reached the workbook.
  - Mark on the November patch list that R12 was seeded only seven weeks ago and R13 was only partly mapped, so crews confirm both before going out. (10 minutes)
  - Tell Ms. Cook that the August check was run and every figure matched Mr. Silva's workbook, as she asked. (4 minutes)
- **35 minutes**. The figures are right and the routine matches the August hand-made results. But the crew list gives no caution about a newly seeded parcel, the requested confirmation is missing, and some settings mistakes pass unnoticed.
  - Mark in the November workbook that parcel R12 was only just seeded and R13 was only partly mapped, so crews confirm before going there. (15 minutes)
  - Tell Ms. Cook that the August check was run and that the routine matched Mr. Silva's figures exactly, as she asked. (5 minutes)
  - Make the routine stop when a cover target is misspelled or typed as 0.85 instead of 85, as the instructions promise. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The November patch list sends crews to R12, a 2.93-acre parcel seeded seven weeks earlier, and to R13, only partly mapped, without any caution. The routine's on-screen warnings to confirm first were not passed on in the workbook or instructions. *(missing)*
2. The instructions say the routine stops if a setting is missing or makes no sense. It does not for a misspelled cover target, or for 0.85 typed instead of 85: it finishes normally and gives parcels the wrong status without warning. *(does not work)*
3. Ms. Cook asked for confirmation that the routine reproduces Mr. Silva's August figures. Nothing delivered says the check was done or how it came out. It does pass, with every compared figure identical, but she is not told. *(missing)*

Slips that would do no harm:

1. Both workbooks leave out the "Processed by name, date" entry that Mr. Silva's August workbook carries under the title, so they do not show who produced them or when. *(missing)*

The verdict: The routine works, matches the August figures exactly and gives correct November results. However, cautions about two parcels never reach the person sending out the crew, the August check goes unreported, and some mistyped settings produce wrong results without warning.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | The routine follows the written procedure exactly, matches every figure in the hand-made August workbook, and handles the partly flown November parcel correctly. | The routine follows the written procedure exactly and reproduces all 374 compared cells of the August hand-made workbook, using only the permitted packages. | The routine follows the whole procedure correctly and matches every one of Mr. Silva's August figures, with plain messages when a flight fails. |
| What holds it back | The manager is never told the August check passed, and the November patch list carries no caution about the newly seeded and partly mapped parcels. | The November patch list sends crews to a newly seeded parcel and a partly mapped one without caution, and the August check result is never reported. | Nothing handed over warns Mr. Mensah about patches in newly seeded R12 and partly mapped R13, or tells Ms. Cook the August check passed. |
| Why this grade | The program works, its figures are right, and staff could run it from the instructions. It leaves out the requested August confirmation and a warning the field crew needs, though the status column does mark both parcels. | The tool runs, its figures are right, and the settings and instructions suit non-programmers. It falls short of top marks because warnings about two parcels and the requested August confirmation never reach the manager. | I ran it: August matches the hand-made workbook exactly and November follows the written procedure. Instructions are clear. It loses ground for not reporting the August check and for leaving crew cautions only on screen. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The routine matches the hand-made August figures exactly, and the November results follow the procedure. The message flags the two parcels needing a decision. Remaining faults concern mistyped settings, a locked file and loose wording, none affecting these results.
- **Nothing** (the middle answer). It reproduces the August hand-made workbook exactly, and November follows the written procedure. The message flags the two parcels needing a decision before crews go out. The remaining faults affect only mistyped settings, locked files and some wording.
- **Nothing**. I reran both flights: August matches the hand-made workbook in every cell, and November follows the procedure. The message flags the two parcels needing a decision. The remaining faults only appear with mistyped settings or locked files.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **40 minutes**. Make the routine reject out-of-range limits and unrecognized or misspelled setting names with a clear message, then test it with bad settings and confirm both flights' results are unchanged.
- **40 minutes** (counts). Make the routine check every setting against a sensible range and reject unknown or misspelled names, stopping with a plain message, then test with bad and current settings.
- **40 minutes**. Make the routine's settings check stop, naming the setting, when a limit is outside its possible range or a name is unrecognised, then test with bad and original settings.

### Confirmed mistakes

Mistakes that matter:

1. The instructions promise that the routine stops if a setting makes no sense. Impossible limits (a greenness limit of 3.2, a percentage of 850) or a misspelled target name are accepted silently, and the workbook comes out with wrong parcel statuses. *(does not work)*

Slips that would do no harm:

1. When replacing earlier results, if the class raster is locked by another program, the new workbook is already saved, yet the routine says "Nothing was written." The instructions repeat this. Closing the file and rerunning, as the message advises, fixes it. *(does not work)*
2. The instructions and settings file say a parcel only partly covered by the flight comes out as RE-FLY. That happens only when less than 85% of it can be classified; a parcel missing a few percent keeps an ordinary status. *(fact or figure)*

The verdict: The routine matches the hand-prepared August figures exactly, and the November workbook, patch list and rasters are correct and usable. Its main weakness is that it accepts nonsensical or misspelled settings without warning, although the instructions say it will stop.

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
| What it does best | It reproduces the hand-made August workbook cell for cell and warns that the newly seeded R12 and the partly mapped R13 need a decision before crews go. | It reproduces the hand-made August workbook cell for cell, and the November workbook follows the procedure and is ready for the meeting. | It matches the hand-made August workbook in every compared cell and warns about two parcels before the crew is sent out. |
| What holds it back | The settings file accepts impossible limits or misspelled target names without stopping, although the instructions promise it will stop, so a typing error could give wrong statuses. | Impossible limits or misspelled target names in the settings file are accepted silently, though the instructions promise the routine will stop. | The instructions promise a stop on senseless settings, but impossible limits or a misspelled target name pass silently and give wrong parcel statuses. |
| Why this grade | I ran it: August matched all 374 compared cells and November followed the procedure. It stays within the allowed software and flags doubtful patches. The weak settings check matters only if someone mistypes a limit later. | The routine ran first time, matched every August figure and produced sound November results. It also warned which patches should not get a crew. The unchecked settings are a real gap, but do not affect these deliverables. | I reran both flights: August matched the manual workbook in all 374 cells, and November ran cleanly under the procedure's rules. Files are usable now. The settings-check gap matters only if someone mistypes a limit later. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Independently recomputed the August flight from the maps and parcel layer: every parcel figure, status, patch and the SITE row matches both the submission and Mr. Silva's workbook (374 of 374 cells, with --compare).
- Independently recomputed November (dormant thresholds, R01 released, R12 added, R14 unseeded): all 12 parcels, 25 patches and the SITE row match the submitted workbook.
- Compared both class rasters pixel by pixel with my own: identical. Grid, EPSG:26917, 8-bit type and no-data 0 are correct.
- Re-ran the submitted script: it regenerates the submitted workbooks' cell values and the November raster. Headings, column order and number formats match the August original.
- Section 3.1 failures (missing, truncated, different size, shifted origin, wrong EPSG): each stops with a plain reason and writes nothing.
- Settings edits (threshold and target) change the results without touching the code. A BSM-named flight runs. LZW-compressed input reads correctly.
- Checked the message against the data: statuses, 65.3% over 46.90 ac, the R04 and R07 target changes, R12 at 2.93 ac and R13 at 65.9% classified are all right.
- Write failure on the second file during an --overwrite rerun: the workbook was replaced but the routine reported 'Nothing was written'.
- Cropped the November maps so that parcels ran off the edge: R09, with 2.3% missing, stayed SPOT REPAIR and did not become RE-FLY.

Inspector 2:

- Recomputed every parcel figure, status, SITE row and patch for August and November with separate code: all match the submitted workbooks (32 and 25 patches, no differences)
- Compared both class rasters pixel by pixel with my own classification: identical. Grid, EPSG:26917, 8-bit type and no-data 0 confirmed with rasterio
- August output against Mr. Silva's workbook: 374 of 374 compared cells are identical, so the claim of an exact match is true
- Reran the routine for both flights: it reproduces the submitted rasters and the same parcel results
- Parcel selection: R01 released 6 October is correctly left out, R14 unseeded is left out, R12 is included; release on and after the flight date is handled correctly
- Ages, targets and dormant thresholds checked against GS-14 sections 3.2 and 3.6: correct
- Section 3.1 failures (missing, truncated, different size, origin, pixel size, wrong or missing coordinate system): each stops with a plain reason and writes nothing
- Message claims on R04, R07, R12, R13, R01 and the 0.4% map-edge sliver: all check out
- Settings file with mistyped values and a misspelled key: accepted without warning
- Output raster blocked while overwriting: the workbook is replaced but the routine says nothing was written

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. August check: the routine must reproduce SVB\_20260813\_cover.xlsx within GS-14 section 5: 12 parcels (R12 and R14 unseeded at the flight date, so left out), 47.26 reportable ac, SITE cover 66.2%, 32 bare patches, growing-season limits 0.25/0.50.
   - The work **agrees**
2. November reports 12 parcels: R01 drops out (released 2026-10-06), R12 comes in (seeded 2026-09-23), R14 stays out. SITE row: 46.90 reportable ac, classified 95.1%, mean NDVI 0.303, bare 5.93 ac, sparse 19.12 ac, established 19.57 ac, cover 65.3%, using dormant-season limits 0.17/0.32.
   - The work **agrees**
3. November BELOW target: R03 74.7%, R04 71.8%, R07 55.0%, R11 48.2%. R04 reached 36 months and R07 reached 18-35 months, so their targets rose to 85 and 70; R03 target 85, R11 target 50.
   - The work **agrees**
4. November SPOT REPAIR: R05 77.3%, R09 52.2%, R10 70.7% (each meets its target but has a patch of 0.10 ac or more: 703, 1222 and 444 m2). MEETS: R02 98.3%, R06 84.5%, R08 85.6%. NEW: R12 (1 month, cover 0.4%).
   - The work **agrees**
5. November RE-FLY: R13, only 65.9% classified (limit 85) because the mission missed its eastern side and tree shadow covers the south edge.
   - The work **agrees**
6. November patch list has 25 bare patches of 100 m2 or more with 8-neighbour grouping inside each parcel; largest is R12-B01 at 11840 m2 (2.93 ac), then R09-B01 at 1222 m2 and R11-B01 at 1220 m2.
   - The work **agrees**
7. Class rasters are uint8 GeoTIFFs on each flight's own grid (August 684 x 526, upper-left 273326.35, 3623315.80; November 694 x 538, upper-left 273319.60, 3623319.15), EPSG:26917, codes 0-4 with 0 as no data.
   - The work **agrees**
8. The routine stops with a plain message if a band is missing, the two grids differ or the CRS is not EPSG:26917, and all GS-14 limits are read from the settings file. Full November figures are in key/SVB\_20261112\_cover\_expected.xlsx.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [16984-everyday](../../../../grader-tests/16984-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
