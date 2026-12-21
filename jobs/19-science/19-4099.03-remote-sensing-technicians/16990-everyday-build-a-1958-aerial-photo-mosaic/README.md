# Build a 1958 aerial photo mosaic

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Technicians](../README.md) › everyday assignment for O\*NET task 16990

> **O\*NET task:** Merge scanned images or build photo mosaics of large areas, using image processing software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Join six scanned 1958 aerial prints of a Florida ranch into one seamless, georeferenced image and report how accurately it fits surveyed ground points. |
|:---|:---|
| Employer (invented) | Hatpin Ecological Restoration, Orlando, FL |
| To hand over | Georeferenced mosaic (GeoTIFF), full-size JPG copy and residuals table (CSV) |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 12) |
| Left for a person after the AI | **35 minutes**, so 94.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 30 minutes, 35 minutes, 40 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Hatpin Ecological Restoration, Orlando, FL**  
> **Ticket GIS-0318: 1958 photo mosaic, Wagner Ranch (Job 26-041)**  
> Opened: Tuesday, August 11, 2026 | Needed by: Friday, August 14  
> From: Heather Spencer, Senior Restoration Ecologist (heather.spencer@hatpinecological.com)  
> Assigned to: Terrence Jackson, Remote Sensing Technician
>
> Hi Terrence,
>
> Good news: Donald Wagner found his grandfather's 1958 air photos in a closet, and they cover the whole ranch from before most of the drainage went in. Could you please build the six scans into one georeferenced mosaic for me?
>
> I'll be tracing marsh and slough edges from it at about 1:6,000 for the restoration permit. Roads and ditches need to run straight through the joins. The gray tones need to match across them too, because a tone step in a marsh looks just like a change in plants. Some prints have had a hard life (see Lucas's scan log), so please use the clean neighboring print wherever there is one.
>
> What I need:
>
> 1. **wagner_1958_mosaic.tif**: GeoTIFF, 8-bit gray, NAD83 Florida State Plane East, US feet (EPSG:2236), 8 ft pixels, north up. Trim it to exactly E 612,000 to 636,000 and N 1,412,000 to 1,434,400. No gaps, print borders or lettering inside that.
> 2. **wagner_1958_mosaic.jpg**: the same picture at full size, for Donald to open on his tablet.
> 3. **wagner_1958_residuals.csv**: the east, north and total error in feet at each of Christine's points, measured on the finished mosaic, with RMS for the control points and the check points separately. I quote the check figure in the permit.
>
> Christine's points are in the CSV, with a picture of each in the PDF. Please keep the five check points out of the fit. I'm hoping for 16 ft (two pixels) RMS or better on those. The ranch is flat as a table, so no terrain model is needed.
>
> Thank you so much. Donald is thrilled that someone is finally using these, and so am I!
>
> Heather

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GCA\_1-04.jpg](inputs/GCA_1-04.jpg) · picture, 427 KB
- [GCA\_1-05.jpg](inputs/GCA_1-05.jpg) · picture, 427 KB
- [GCA\_1-06.jpg](inputs/GCA_1-06.jpg) · picture, 391 KB
- [GCA\_2-11.jpg](inputs/GCA_2-11.jpg) · picture, 440 KB
- [GCA\_2-12.jpg](inputs/GCA_2-12.jpg) · picture, 390 KB
- [GCA\_2-13.jpg](inputs/GCA_2-13.jpg) · picture, 405 KB
- [wagner\_control\_points.csv](inputs/wagner_control_points.csv) · CSV table, 2 KB
- [wagner\_print\_log\_and\_control\_cards.pdf](inputs/wagner_print_log_and_control_cards.pdf) · PDF, 155 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [wagner\_1958\_mosaic.jpg](output/wagner_1958_mosaic.jpg) · picture, 2.6 MB
- [wagner\_1958\_mosaic.tif](output/wagner_1958_mosaic.tif) · picture, 5.7 MB
- [wagner\_1958\_residuals.csv](output/wagner_1958_residuals.csv) · CSV table, 2 KB

wagner\_1958\_mosaic.jpg:

<a href="preview/1.webp"><img src="preview/1.webp" alt="wagner_1958_mosaic.jpg, page 1" width="420"></a>

wagner\_1958\_mosaic.tif:

<a href="preview/2.webp"><img src="preview/2.webp" alt="wagner_1958_mosaic.tif, page 1" width="420"></a>

Covering note. The graders had it too.

> Heather,
>
> The 1958 mosaic is finished, and the figure for your permit is **7.1 ft RMS at the five check points**, against your 16 ft target. Christine's check points stayed out of the fit. The 15 control points come to 2.2 ft RMS.
>
> **Position**
> - **Worst point:** W-22, the south end of the ditch, is off by 13.7 ft, nearly all of it north-south. The other four check points are within about 6 ft.
> - **Why W-22 is high:** I measured to where the dark channel visibly stops. Christine's card marks the point about 15 ft short of that, so much of the error is probably how "end of ditch" is defined. I left it in the RMS as measured.
> - **Joins:** neighboring prints agree to about 2 ft, a quarter of a pixel. Roads and ditches run straight through every join I checked.
>
> **Tone**
> - **Matching:** the prints originally differed by about 20 gray levels at the joins, and now typically differ by about 1. The few joins that cross dark, wet ground are within 2.
> - **One assumption:** I also removed a gradual west-to-east darkening, assuming the county road surface was equally bright along its length. Use the grays to compare one area with another, not as absolute brightness.
>
> **Damaged prints**
>
> | Damage | Clean print used |
> |---|---|
> | Lake glare on 1-05 | 1-06 |
> | Water stain on 1-06 | 1-05 |
> | "Bull Pasture" grease pencil on 2-12 | 2-11 |
> | Torn, creased corner of 2-13 | Neighboring prints |
>
> I also replaced about 65 small spots, mostly dust and hairs, with the same ground from a neighboring print. Nothing was painted in, and Donald's prints and scans are unchanged.
>
> **Watch for these when you trace**
>
> About a third of the area is on only one print, so some white specks and hairs remain there. These fall in marsh and are not features on the ground:
> - A curved hair at about E 614,240, N 1,420,240
> - A curved hair crossing a marsh edge at about E 634,160, N 1,415,420
> - A white speck at about E 614,870, N 1,419,160
>
> The TIFF has your exact limits, 8 ft pixels and EPSG:2236, with no gaps, borders or lettering. The JPEG for Donald is the same picture at full size (3,000 x 2,800). In the CSV, errors are mosaic position minus Christine's survey, and the two RMS rows are at the bottom.
>
> Files are in output/:
> - wagner_1958_mosaic.tif
> - wagner_1958_mosaic.jpg
> - wagner_1958_residuals.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 1 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The map picture covers exactly the area asked for. Roads, ditches and gray tones run cleanly across the joins, and the damaged print areas were avoided. Check-point error is 7.1 feet, well inside the 16-foot goal.
- **Nothing** (counts). The picture is the right size, place and format. Roads and ditches run straight through, tones match, and damaged areas were avoided. Check-point error is 7.1 ft, well inside the 16 ft hoped for.
- **Nothing**. The map picture sits where the surveyed points say it should, joins are invisible, damaged areas are replaced with clean prints, and the check error is 7.1 feet against a 16-foot goal. All three files match the request.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The mosaic is ready to trace from: exact limits, invisible joins, matched tones, damaged areas replaced from clean prints, and a check error of 7.1 ft against the 16 ft goal. Only a few thin dust hairs remain, where no second print exists.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Roads, ditches and gray tones run through the joins with no visible step, and check-point error is 7.1 ft against a 16 ft goal. | Roads, ditches and gray tones run through the joins with no visible step, and check points come in at 7.1 ft RMS against a 16 ft target. | All six scans join into one seamless, evenly toned, correctly placed picture, with the glare, stain, grease pencil and torn corner all avoided. |
| What holds it back | No note explains which print was used where, or why check point W-22 is off by 13.7 ft; small dust and hair marks remain. | No note explains the 13.7 ft miss at W-22 or which print was used where, and a few small lint marks remain. | No note says which print was used where or explains the 13.7 ft error at W-22, and a few dust specks and hairs remain. |
| Why this grade | The map picture meets the requested size, position and coordinate system exactly. Glare, stain, tear and grease pencil are all gone, joins are invisible, and the accuracy figures hold up when plotted on the image. | The map picture has the exact size, position and format requested. Glare, stain, pencil lettering and torn corner are all gone, joins are invisible, and the reported errors match the image and beat the target comfortably. | Roads and ditches run straight through the joins, marsh tones match, and damaged areas were replaced from clean prints. The check error is 7.1 ft against a hoped-for 16. Most professionals would leave some visible seam or tone step. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The map picture has the right position, size and even tones, and roads and ditches run straight. Accuracy is well inside the target. The few leftover specks and hairs look like dust, and the message warns about them generally.
- **Nothing** (the middle answer). The map picture has the right limits, position, even tones and straight joins, and beats the accuracy target. The few leftover dust specks and hairs plainly look like print flaws and would not mislead someone tracing marsh edges.
- **Nothing**. The mosaic is accurately placed, evenly toned and clean across its joins, with honest error figures well inside the target. The few leftover specks and hairs look plainly like dust, and the message warns that some remain.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**. Scan every marsh and slough edge on the mosaic at full zoom, check suspect marks against the scans, and add all remaining hairs and specks with coordinates to the message's warning list.
- **35 minutes** (counts). Scan the areas covered by only one print at tracing zoom, log every leftover hair and speck in or touching a marsh, and replace the message's three-item warning with the full list.
- **40 minutes**. Check all ground covered by only one print, zoomed in, for leftover hairs and specks, then list every one in or touching a marsh, with coordinates, in the message.

### Confirmed mistakes

Mistakes that matter:

1. The message warns of only three leftover print flaws in marsh. Others remain unmentioned, including a hair across a small marsh's rim near E 616,200, N 1,417,080 and a speck inside another near E 612,745, N 1,428,920. They could be traced as real features. *(missing)*

Slips that would do no harm:

1. At least four small white dust specks remain where a neighboring print is clean, one on the lake's northeast shore. The request was to use the clean print, and the message wrongly says leftover specks are only where one print covers the ground. *(does not work)*

The verdict: The mosaic is accurate, complete and evenly toned, with straight joins and a 7.1 ft check error, well inside the 16 ft goal. Its warning list of leftover hairs and specks is incomplete, so someone tracing marsh edges could mistake a print flaw for ground.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Six damaged prints become one seamless, evenly toned, correctly positioned mosaic, with check error of 7.1 ft against a 16 ft target. | Six damaged prints become one seamless, tone-matched mosaic to exact specification, with independent check error of 7.1 ft against a 16 ft target. | Six worn prints become one seamless, evenly toned map, with check points off by only 7.1 ft against a 16 ft target. |
| What holds it back | The warning list names only three leftover print flaws in marsh, missing a hair on one marsh rim and a speck inside another. | Its list of leftover print flaws in marshes is incomplete, so a hair or speck could be mistaken for a real feature. | The list of leftover hairs and specks in marshes is incomplete, and a few specks remain where a clean print was available. |
| Why this grade | The map picture is accurate, seamless and ready to trace, and the damaged areas were replaced from clean prints. A few small dust marks remain and the warning list is incomplete, but most professionals would leave more flaws. | The map is accurate, the joins are invisible, the damaged areas are replaced and the error figures are honest. A few dust specks and unlisted hairs remain, but they are small, recognizable and easily worked around. | The map meets the exact specification, hides its joins, avoids the damaged areas and reports position error honestly. The unlisted hairs and specks are small and mostly recognisable as dust, so tracing can start now. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- GeoTIFF tags: 3000 x 2800, 8-bit gray, 8 ft pixels, upper-left corner E 612,000 / N 1,434,400, EPSG:2236. All as asked.
- JPEG against TIFF: same size and same picture (largest difference 9 gray levels, mean 0.8). No empty pixels, borders or lettering inside the limits.
- Plotted all 20 survey coordinates on the mosaic: every one lands on its feature within about a pixel or two. No point is misplaced.
- Recalculated the residuals CSV: differences, totals and both RMS rows are right (control 2.2 ft, check 7.1 ft).
- W-22: the dark channel in the mosaic does end near N 1,430,486, as reported. The effect on the RMS is disclosed in the message.
- Matched each scan to the mosaic to see which print was used where. Lake glare, water stain, grease pencil and torn corner are all replaced from clean prints.
- Tone steps across every join: median under 1 gray level, with a few spots up to about 5. Raw print differences were up to about 35.
- Enlarged views along the county road, main canal and ranch roads: no visible breaks at the joins.
- Single-print coverage is about 30% of the area, which agrees with 'about a third'.
- Searched the single-print areas for leftover hairs and specks and compared them with the message's warning list: several are not listed, including some at marsh edges.

Inspector 2:

- GeoTIFF tags: EPSG:2236, 8 ft pixels, origin E 612,000 / N 1,434,400, 3000 x 2800, 8-bit gray, north up. This gives exactly the limits asked for.
- JPEG against TIFF: same size and same picture (mean difference 0.8 gray levels, maximum 9).
- Gaps, borders, lettering: none found inside the limits. Grease pencil, water stain, lake glare and torn corner are all absent from the mosaic.
- Residuals CSV: survey coordinates match Christine's file. Errors and RMS recompute to 2.2 ft control and 7.1 ft check. The one oddity is W-25 east, which prints -0.9 where its own coordinates give -1.0, with no effect on the result.
- Independent position check: matched the scan patches at Christine's marked pixels to the mosaic. Check points came out at about 5.7 ft RMS, consistent with the claim and well under 16 ft.
- W-22: the dark channel does end about 11 to 14 ft south of the surveyed point, so the message's explanation holds.
- Joins, geometry: registered all six scans to the mosaic and measured relative shift at 271 places along the joins. The median is about 1.3 ft and the worst about 7 ft. Roads and ditches run through without visible jogs.
- Joins, tone: the median step is about 0.7 gray level and the 90th percentile about 2.2. The larger readings were caused by grease pencil on the unused print, not by the mosaic.
- Single-print coverage: 30% of the area, which matches 'about a third'.
- Searched the mosaic for leftover specks and hairs and compared each with the other prints covering the same ground. Found unlisted ones in wetlands, and some where a clean print exists.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Mosaic grid is exactly 3000 columns by 2800 rows: (636,000-612,000)/8 by (1,434,400-1,412,000)/8, upper left corner E 612,000 N 1,434,400, 8 ft pixels, EPSG:2236, single-band 8-bit, north up.
   - The work **agrees**
2. The six frames fully cover the limits even after every damaged area is left out: a reference build had zero empty pixels, with no borders, fiducial marks or lettering inside.
   - The work **agrees**
3. Line 2 frames (2-11, 2-12, 2-13) are scanned south up and must be turned about 180 degrees. West to east the layout is 1-04, 1-05, 1-06 in the north and 2-13, 2-12, 2-11 in the south.
   - The work **agrees**
4. Check point RMS of about 8 to 13 ft is achievable, so the 16 ft goal can be met. The reference block fit (projective per frame plus tie points) gave 7.7 ft over 11 check observations (max 13 ft) and 4.3 ft on control; projective fits frame by frame gave 8.9 ft on checks. Affine fits leave about 20 ft because of camera tilt and miss the goal.
   - The work **agrees**
5. Residuals table has 20 points: 15 control (W-01 to W-15) and 5 check (W-21 to W-25), with separate RMS figures. Check points are not used in the fit.
   - The work **agrees**
6. Clean sources for the blemishes: the lake comes from 1-06 (sun glare on 1-05); the water stain at the left of 1-06, near E 623,850 N 1,431,000, is replaced from 1-05 or 1-04; the Bull Pasture grease pencil on 2-12 is replaced from 2-11; the torn corner of 2-13, near E 624,500 N 1,425,000, is replaced from 2-12, 1-05 or 1-04.
   - The work **agrees**
7. Tones: the frames differ in overall brightness (1-05 lightest, 2-12 and 1-06 darkest) and darken toward the corners, so they need balancing. Seams should show no visible step across marshes, sloughs or pastures, and roads and ditches should be continuous within about one to two pixels.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
