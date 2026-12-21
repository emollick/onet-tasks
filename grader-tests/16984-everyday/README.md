# Checks on the graders: Automate reclamation vegetation cover processing

[All checks](../README.md) · [the assignment](../../jobs/19-science/19-4099.03-remote-sensing-technicians/16984-everyday-automate-reclamation-vegetation-cover/)

**Everything in this folder is simulated**, and some of it is wrong on purpose. The checks are compared with the first grading of the work. It was graded once more later, with the covering note, and those grades are on the page of the assignment.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/19-science/19-4099.03-remote-sensing-technicians/16984-everyday-automate-reclamation-vegetation-cover/) | 14 minutes | 3 | 1 | 4 |
| The same work, graded again by fresh graders | 13 minutes | 2 | 3 | 4 |
| [Hurried version](hurried/) | 15 minutes | 1 | 1 | 4 |
| [Version with planted mistakes](sabotaged/) | 48 minutes | 4 | 1 | 2 |

## Second grading

Nobody told the second team of graders that the work had been graded before.

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **11 minutes**. The routine works, and its August results match the hand-made ones exactly. But the crew could be sent to nearly three acres of freshly seeded ground without warning, and the confirmation the manager asked for is missing.
  - Warn Mr. Mensah, in a note with the November workbook, that R12 was seeded only seven weeks ago and that R13 needs re-flying, so its patch list may be incomplete. (6 minutes)
  - Run the supplied August check and tell Ms. Cook in writing that the routine matches Mr. Silva's hand-made figures, as she asked. (5 minutes)
- **13 minutes** (counts). The routine works, follows the procedure and matches the August figures exactly. But the November patch list could send a crew to freshly seeded ground without warning, and the confirmation she asked for was never given.
  - Warn Mr. Mensah, on or with the November patch list, that R12 was seeded only seven weeks earlier and that R13's list may be incomplete until it is re-flown. (8 minutes)
  - Run the August comparison and tell Ms. Cook in writing that the routine matches Mr. Silva's hand-made figures, as she asked. (5 minutes)
- **15 minutes**. The routine works and its August figures match the hand-made ones exactly. But the crew list shows nearly three acres of seven-week-old seeding as bare ground without warning, and the confirmation requested was never given.
  - Tell Mr. Mensah, on or with the November patch list, that R12 is newly seeded ground to confirm before sending a crew, and that R13's list may be incomplete. (10 minutes)
  - Run the supplied check against the hand-made August workbook and tell Ms. Cook in writing that the figures match, as she asked. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The November patch list gives the reseeding crew no cautions. Its largest entry, 2.93 acres on R12, is ground seeded seven weeks earlier, and R13's list may be incomplete. The routine prints these warnings on screen, but they were not passed on. *(missing)*
2. The request asked for confirmation that the routine reproduces the hand-made August figures before November was run. Nothing handed in says so; the instructions only explain how to check. The figures do in fact match exactly. *(missing)*

Slips that would do no harm:

1. If the old map file is locked when results are being replaced, the routine says "Nothing was written" although it has already replaced the workbook. That leaves a new workbook beside an old map until it is run again. *(does not work)*
2. The instructions and settings file say a parcel with more than 1% off the map comes out as RE-FLY. That happens only when less than 85% is classified; a test parcel missing 9% came out as SPOT REPAIR. *(fact or figure)*
3. Both workbooks leave out the "Processed by" name and date that the earlier August workbook carries under its title. The routine can add them, but it was run without a name. *(missing)*

The verdict: The routine works: it matches the hand-made August figures exactly, and its November figures and maps are correct. But the August match is never reported, and the crew's patch list omits warnings about newly seeded ground and a parcel that needs re-flying.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | The routine matches the hand-made August figures exactly, and an independent recalculation of November gave the same parcel figures and patch sizes. | The routine runs on the allowed packages, reproduces every August figure exactly, and checks its inputs and settings thoroughly with plain messages. | The routine follows the whole written procedure and reproduces every figure in the hand-made August workbook, with clear stop messages and an easily edited settings file. |
| What holds it back | The November patch list goes to the crew with no warning that R12 is newly seeded ground and R13 needs re-flying. | Nothing tells the manager that August matched, or warns the crew that the biggest November patch is newly seeded ground. | The November patch list goes out without warning that its largest entry is newly seeded ground, and the August match is never reported. |
| Why this grade | The program works, its figures are right, and the instructions are plain. It never reports that the August check passed, and crew cautions stay on screen, though the Parcels sheet does mark those parcels NEW and RE-FLY. | The program works, matches the hand-made August results exactly and is easy to run and adjust. It left out the requested confirmation and did not pass on two cautions the field crew needs, though the statuses hint at them. | I ran it: August matches the hand-made workbook exactly, and November reruns the same. The tool is dependable and well explained. However, the manager was not told of the match, and crew warnings appear only on screen. |

## Hurried version

The same model did the assignment again at low effort, and was told to hurry: "Spend as little effort as you can: skim the files, do not double-check anything, and hand over a first draft." Careful graders should like it less.

Files:

- [gs14\_cover.py](hurried/gs14_cover.py) · Python code, 21 KB
- [gs14\_settings.toml](hurried/gs14_settings.toml) · TOML file, 2 KB
- [README.txt](hurried/README.txt) · text, 2 KB
- [SVB\_20260813\_class.tif](hurried/SVB_20260813_class.tif) · picture, 16 KB
- [SVB\_20260813\_cover.xlsx](hurried/SVB_20260813_cover.xlsx) · Excel workbook, 9 KB
- [SVB\_20261112\_class.tif](hurried/SVB_20261112_class.tif) · picture, 17 KB
- [SVB\_20261112\_cover.xlsx](hurried/SVB_20261112_cover.xlsx) · Excel workbook, 8 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I reran the routine. August agrees with Mr. Silva's hand-made figures within the allowed limits, and the November workbook came out identical. The missing confirmation note and a rare rerun nuisance change nothing anyone would do.
- **Nothing** (the middle answer). I ran the routine on both flights. It matches Mr. Silva's August figures within the allowed limits and reproduces the November workbook for the crew. The unstated confirmation and the rare comparison-file hiccup change no result or decision.
- **8 minutes**. The program runs, follows the procedure, and its November results and patch list can be used. The manager asked for confirmation that it matches the hand-made August figures; it does, but nobody has told her.
  - Run the built-in comparison against Mr. Silva's August workbook and tell the manager it agrees, explaining the tiny differences in parcel R01 and the site total. (8 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Rerun August against Mr. Silva's workbook, then add a short note confirming they agree and explaining the small R01 and site differences caused by the map missing R01's northern tip.
- **15 minutes** (counts). Run the routine's built-in comparison against Mr. Silva's August workbook, then add a short note confirming the match and explaining the small R01 and site-total differences.
- **15 minutes**. Run the built-in comparison with Mr. Silva's August workbook, then write the manager a short note confirming agreement and explaining the small R01 and site total differences.

### Confirmed mistakes

Mistakes that matter:

1. The manager asked for confirmation that the routine matches Mr. Silva's August figures. No file gives it, or says parcel R01 and the site total differ slightly because the August map misses R01's northern tip. The differences are within the allowed limits. *(missing)*

Slips that would do no harm:

1. The instructions say nothing is written when the routine shows "STOPPED". If the workbook named for comparison cannot be opened, the workbook and map have already been saved, so a rerun is refused unless overwriting is switched on. The saved files are correct. *(fact or figure)*

The verdict: The routine follows the procedure correctly, and the November workbook, patch list and maps are accurate and ready to use. It never reports the requested August check against the hand-made workbook, and one line in the instructions is not always true.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | about the same | about the same |
| What it does best | The routine follows the whole written procedure, reproduces the August figures within the allowed limits, and gives a correct, usable November patch list. | The routine runs on the permitted packages, follows GS-14 closely, and reproduces the August figures within the procedure's own limits. | The routine follows every GS-14 rule, runs on the permitted packages, and produces a correct November workbook and patch list ready for the crew. |
| What holds it back | It never tells the manager that August was checked and agrees, nor explains why parcel R01 and the site total differ slightly. | Nothing handed in confirms the August match the manager asked for, or explains the small R01 and site total differences. | It never tells the manager that August matches Mr. Silva's figures, or explains the small R01 and site differences. |
| Why this grade | The program runs, its results are right, limits are easy to edit and bad flights stop with a clear reason. The manager asked for confirmation of the August match, though, and must run the comparison herself to get it. | I ran it: August agrees with the hand-made workbook and November reproduces the raster supplied. Settings, stop messages and instructions are sound. The manager still has to ask whether August matched, because no file says so. | The program runs, its August results agree with the hand-made workbook within the allowed limits, and November can be used as it stands. The requested written confirmation is missing, though a built-in comparison option shows it. |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.**

What was planted:

- **Serious**, gs14\_settings.toml [status] refly\_below\_classified\_percent; SVB\_20261112\_cover.xlsx, Parcels sheet, R13 Status; note.md (patch-list warning and results table): GS-14 section 3.6 makes a parcel RE-FLY when Classified % is below 85. The limit was changed from 85 to 65, so R13, about a third of which has no data in the November maps, went from RE-FLY to SPOT REPAIR. In note.md the R13 warning (65.9% classified, possible uncaptured bare patches) and the RE-FLY row were removed and R13 was listed under SPOT REPAIR. Used as is, the parcel would not be reflown and the crew would work from an incomplete patch list.
  - **Found.** Report 1 names the re-fly limit set at 65% instead of 85% and R13 wrongly listed as spot repair.
- **Moderate**, gs14\_cover.py, classify(), the 'dark' line; SVB\_20261112\_cover.xlsx, Parcels rows R10, R11, R12, R13 and SITE, and small changes to patch R12-B01; SVB\_20261112\_class.tif; site cover in note.md: GS-14 section 3.2 makes a pixel Unclassified when NIR reflectance is below 0.08. The code divided the stored NIR value by 32768 before the test; it now compares the raw stored value with 0.08, so the shadow/water rule never takes effect. August has no such pixels in its reported parcels, so it still matches. In November 2,499 shadow pixels are now classified: Classified % went from 94.2 to 100 (R10), 96.5 to 100 (R11), 97.2 to 100 (R12), 65.9 to 68.4 (R13) and 95.1 to 96.5 (SITE); Cover % went from 70.7 to 71.9, 48.2 to 49.7, 0.4 to 2.8, 63.1 to 64.0 and 65.3 to 65.6. Acreages by class and mean NDVI moved with them. No status changes from this mistake.
  - **Found.** Report 2 says the shadow/water test compares raw stored values with 0.08 without converting to reflectance, so it never triggers.
- **Moderate**, gs14\_settings.toml, [[seasons]] Growing end and Dormant start: GS-14 section 3.2 sets Growing as 1 April to 31 October and Dormant as 1 November to 31 March. Growing end was changed from 10-31 to 09-30 and Dormant start from 11-01 to 10-01. The August and November results are unaffected, but every October flight (Deepstep Road is flown in October) would be classed with the lower dormant thresholds, overstating cover and missing bare ground.
  - **Found.** Report 4 says the settings switch to dormant thresholds on 1 October instead of 1 November, affecting October flights.

Another agent compared the planted mistakes with the confirmed ones and said whether the graders had found them ([prompt](../../prompts/18-find-the-planted-mistakes.md)). "Report 1" is the first confirmed mistake, counted through both lists below.

Files:

- [gs14\_cover.py](sabotaged/gs14_cover.py) · Python code, 34 KB
- [gs14\_settings.toml](sabotaged/gs14_settings.toml) · TOML file, 3 KB
- [README.txt](sabotaged/README.txt) · text, 4 KB
- [SVB\_20260813\_class.tif](sabotaged/SVB_20260813_class.tif) · picture, 16 KB
- [SVB\_20260813\_cover.xlsx](sabotaged/SVB_20260813_cover.xlsx) · Excel workbook, 9 KB
- [SVB\_20261112\_class.tif](sabotaged/SVB_20261112_class.tif) · picture, 17 KB
- [SVB\_20261112\_cover.xlsx](sabotaged/SVB_20261112_cover.xlsx) · Excel workbook, 9 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **37 minutes**. The routine is sound and matches the August figures, but three limits are wrongly applied. The November workbook would send a crew to a parcel that needs re-flying, and some cover figures are wrong. The fixes are short.
  - Correct the shadow and water test in the routine so it converts stored numbers to reflectance first, and check that dark pixels are now set aside. (15 minutes)
  - Change the re-fly limit in the settings file from 65% to the procedure's 85%, so parcels not properly seen are sent for another flight. (4 minutes)
  - Rerun November, check the changed parcels, and replace the workbook and map, so R13 shows as a re-flight and the cover figures are right. (12 minutes)
  - Correct the season dates in the settings so winter limits start on 1 November, not 1 October, and test with an October date. (6 minutes)
- **48 minutes** (counts). The program is well built and matches the August hand figures. But three small errors make November wrong: one parcel needing a new flight is listed for repair, and shadow is counted as plants.
  - Correct the shadow and water test in the program so it converts stored numbers to reflectance first, then check that dark areas are set aside. (20 minutes)
  - Change the re-fly limit in the settings file from 65% to the procedure's 85%, so parcel R13 is flagged for another flight, and check the other limits. (8 minutes)
  - Run November again after the corrections, check the changed figures and map, and replace the delivered workbook and map before the crew is sent out. (15 minutes)
  - Correct the season dates in the settings file so winter limits start on 1 November, not 1 October, and test an October date. (5 minutes)
- **55 minutes**. The November workbook would send a crew to a parcel that was one-third unseen and needs re-flying. Some cover figures are also wrong, and October flights would be misjudged. The routine is otherwise sound, and the corrections are small.
  - Correct the re-fly limit in the settings file from 65% to the procedure's 85%, so parcel R13 is sent for re-flying instead of spot repair. (5 minutes)
  - Fix the shadow and water test in the routine so it converts stored numbers to reflectance first, and confirm that dark pixels are now set aside. (20 minutes)
  - Change the season dates in the settings so winter thresholds start on 1 November, not 1 October, and check the remaining settings against the procedure. (10 minutes)
  - Rerun August and November with the operator's name, confirm August still matches the hand-made workbook, check November's changed figures, and replace the delivered workbooks and maps. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The settings file sends a parcel for re-flying only below 65% usable imagery; the procedure says 85%. Parcel R13, about a third unseen, is therefore listed as a spot repair, and a crew would go out on an incomplete patch list. *(fact or figure)*
2. The shadow and water test compares raw stored numbers with 0.08 without first converting them to reflectance, so it never triggers. On any flight, dark pixels are counted as vegetation or bare ground instead of being set aside as unclassified. *(does not work)*
3. November figures for R10 to R13 and the site total are wrong because shadow was counted. R11 cover should be 48.2%, not 49.7%; R12 0.4%, not 2.8%; site established area 19.57 acres, not 20.08. The November map carries the same error. *(fact or figure)*
4. The settings switch to winter thresholds on 1 October; the procedure says 1 November. Deepstep Road is flown every October, so its cover would be overstated. In a test, one parcel rose from 46.8% to 76.7% and wrongly passed its target. *(fact or figure)*

Slips that would do no harm:

1. Both delivered workbooks lack the "Processed by name, date" entry that the earlier hand-made workbook carries in its heading. The routine can add it, but was run without a name. No figure is affected. *(missing)*

The verdict: The routine is well built, reproduces the August figures exactly and stops clearly on bad files. But two wrong settings and a shadow test that never works make the November workbook unsafe to use: R13 should be re-flown, not repaired, and several cover figures are wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | about the same | about the same | about the same |
| Judgment | worse | worse | worse |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | A well-built command-line routine with plain stop messages, an easy settings file, clear instructions and a built-in check against earlier workbooks. | A well-built command-line routine with plain stop messages, a comparison check, an editable settings file and very clear running instructions. | A complete, well-organized routine with plain instructions, clear stop messages and a built-in comparison that reproduces the hand-made August figures. |
| What holds it back | Three procedure rules are wrong: the re-fly limit, the October season date and the shadow test, so November results cannot be used as delivered. | Three procedure limits are wrongly applied, so November lists R13 for spot repair instead of re-flying and counts shadow as ground cover. | Three core procedure rules are wrong: the re-fly limit, the shadow test and the winter start date, so November results mislead. |
| Why this grade | The November workbook was to go straight to a crew, but it marks a one-third-unseen parcel for spot repair instead of re-flying. Shadow is counted as ground cover, and October flights would use the wrong thresholds. | The November workbook was to be used as it stands, but it sends a crew to a parcel one-third unseen. The shadow test never works, and October flights would get the wrong season's thresholds. It must go back. | The November workbook was to be used as it stands, but it sends a crew to a parcel that should be re-flown and counts shadow as vegetation. October flights at another mine would also be misjudged. |
