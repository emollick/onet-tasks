# Run the 2025 lake phosphorus loading model

[All jobs](../../../README.md) › [Education](../../README.md) › [Geography Teachers, Postsecondary](../README.md) › everyday assignment for O\*NET task 6028

> **O\*NET task:** Perform spatial analysis and modeling using geographic information system techniques.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Run a GIS model of phosphorus reaching a lake from 14 sub-basins, compare it with 2021, and deliver a results workbook, map sheet and load raster. |
|:---|:---|
| Employer (invented) | Chuckanut Bay Polytechnic University (Watershed Analysis Lab, Department of Geography), Bellingham, WA |
| To hand over | Excel results workbook, 11 x 17 PDF map sheet and GeoTIFF load surface |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 16) |
| Left for a person after the AI | **18 minutes**, so 98.1% of a person's time is saved (three judges: nothing, 18 minutes, 45 minutes) |
| Judges from other companies say | GPT-6.1 Terra: 25 minutes; DeepSeek V4.1 Flash: 30 minutes |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Doris Jensen <djensen@chuckanutbaypoly.edu>  
> **To:** Paul Howell <phowell@chuckanutbaypoly.edu>  
> **Date:** Monday, December 14, 2026, 8:12 AM  
> **Subject:** Carver Lake phosphorus model, 2025 run: due Thursday noon
>
> Paul,
>
> The 2025 land cover for Carver Lake is finished, so the phosphorus loading model is due for its 2025 run. Please take it from start to finish. Homer Thomas at the Carver Lake Watershed District puts it in front of his board on January 14. They will use it to choose the three sub-basins that get retrofit money first.
>
> Follow Kwame's protocol (v2.1) exactly. Rerun 2021 first and confirm that you reproduce the results Ebony filed in 2022. If you can't match her within the protocol's tolerance, find out why before you touch 2025.
>
> I need three files by noon Thursday, December 17:
>
> 1. The results workbook (.xlsx), with every sheet the protocol lists. State on Run info how closely your 2021 rerun matched.
> 2. The map sheet (.pdf), 11 x 17. On the change panel, mark the three sub-basins with the largest increase in kg/yr and give the figure for each. The board will see this projected and on paper, so it has to stand on its own.
> 3. The 2025 load surface (.tif).
>
> The board will ask why load went up in those three. The Drivers sheet has to answer that in terms of what was converted to what, plus septic, and the lines must sum to the change. Add a sentence or two in plain English for each sub-basin at the top of that sheet. Homer will read them aloud.
>
> Report the gage check as it comes out. Do not tune anything.
>
> These go to Homer under the lab's name the same afternoon. Check your totals across sheets and against the map before you send them to me.
>
> Doris
>
> Doris Jensen  
> Chair, Department of Geography  
> Director, Watershed Analysis Lab  
> Chuckanut Bay Polytechnic University, Bellingham, WA
>
> **Attachments:**
> - WAL-CL-02_run_protocol_v2.1.docx
> - carver_lc2021.tif
> - carver_lc2025.tif
> - carver_subbasins.geojson
> - carver_hydrography.geojson
> - wchd_oss_export_2026-11-18.csv
> - tributary_tp_loads_WY2019-2025.csv
> - carver_tp_results_2021.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [WAL-CL-02\_run\_protocol\_v2.1.docx](inputs/WAL-CL-02_run_protocol_v2.1.docx) · Word document, 40 KB
- [carver\_hydrography.geojson](inputs/carver_hydrography.geojson) · map data, 71 KB
- [carver\_lc2021.tif](inputs/carver_lc2021.tif) · picture, 72 KB
- [carver\_lc2025.tif](inputs/carver_lc2025.tif) · picture, 87 KB
- [carver\_subbasins.geojson](inputs/carver_subbasins.geojson) · map data, 106 KB
- [carver\_tp\_results\_2021.xlsx](inputs/carver_tp_results_2021.xlsx) · Excel workbook, 10 KB
- [tributary\_tp\_loads\_WY2019-2025.csv](inputs/tributary_tp_loads_WY2019-2025.csv) · CSV table, 2 KB
- [wchd\_oss\_export\_2026-11-18.csv](inputs/wchd_oss_export_2026-11-18.csv) · CSV table, 31 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [carver\_tp\_load\_2025.tif](output/carver_tp_load_2025.tif) · picture, 3.7 MB
- [carver\_tp\_map\_2025.pdf](output/carver_tp_map_2025.pdf) · PDF, 380 KB
- [carver\_tp\_results\_2025.xlsx](output/carver_tp_results_2025.xlsx) · Excel workbook, 37 KB

carver\_tp\_load\_2025.tif (map data without colors of its own, shown here in gray):

<a href="preview/1.webp"><img src="preview/1.webp" alt="carver_tp_load_2025.tif, page 1" width="420"></a>

carver\_tp\_map\_2025.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="carver_tp_map_2025.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Doris,
>
> The 2025 results workbook, map sheet and load surface are finished. My 2021 rerun reproduces Ebony's filed results: the largest difference in any sub-basin total is 0.02%, against the 2% tolerance, and it comes from rounding.
>
> Total modeled load rose from 455 to 532 kg/yr (+77, or 17%). The three largest increases are:
>
> | Sub-basin | 2021 (kg/yr) | 2025 (kg/yr) | Change (kg/yr) | Main cause |
> |---|---|---|---|---|
> | CL-10 Dodd Creek | 36.3 | 67.8 | +31.5 | 68 new septic systems (+15.1) and about 25 ha developed (+14.1) |
> | CL-07 Lower Tarbell Creek | 73.6 | 86.0 | +12.4 | About 32 ha developed (+13.9); septic fell by 0.8 |
> | CL-06 South Fork Tarbell, Lower | 26.9 | 36.2 | +9.3 | One 20-ha forest block cleared (+7.1) |
>
> **Before this goes to Homer**
>
> 1. **CL-06 may be a poor fit for retrofit money.** Most of its increase comes from that one clearing, which looks like a timber harvest. I inferred that from its shape and from what happened elsewhere: outside the Quarry Creek sub-basin, every cell that was bare in 2021 had vegetation again by 2025. The load may fade without a retrofit. The Drivers sheet and the map both say so; please confirm you are comfortable with that wording. CL-01 and CL-03, next in rank, also owe much of their increase to clearing.
>
> 2. **Dodd Creek fails the gage check.** The model gives 67.8 kg/yr and the gage 97.0, a difference of −30.1% against the ±25% criterion. The other four stations are within it. The likely reason is construction runoff, which two land cover dates cannot show, but the data do not prove it. Dodd Creek still ranks first, because the gage shows an even larger rise than the model. I adjusted nothing.
>
> **To complete on Run info**
> - "Checked by" is blank.
> - "Status" reads "For review. Not yet delivered to the District".
> - "Run by" reads P. Howell, and the date is given only as December 2026.
>
> **Method note:** 900 cells (9 ha) have centers exactly on a sub-basin boundary, so no sub-basin contains them. I left them out, which is what reproduces Ebony's areas. They would add 0.7 kg/yr, and they appear as small NoData gaps in the load surface.
>
> Totals agree across the sheets, the load surface and the map. The Drivers lines sum to the change for all three sub-basins. The map stays readable in grayscale.
>
> Paul
>
> Files are in output/:
> - carver_tp_results_2025.xlsx
> - carver_tp_map_2025.pdf
> - carver_tp_load_2025.tif

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 18 minutes | 1 | 2 |
| Without it | 10 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The totals agree across sheets and map, the 2021 rerun matches, and the three largest increases are clearly marked and explained. One unlabeled strip and a slightly overshooting pointer line on the maps would not change the board's choice.
- **Nothing** (the middle answer). The three priority areas, their figures and the reasons are clear and agree across the files. One unlabeled strip and a slightly long pointer line on the map are small blemishes that would not change the board's choice.
- **Nothing**. The totals agree across all three files, the 2021 check matches, and the three priority areas are clearly marked and explained. One unlabeled strip and a slightly long pointer line on the map would not change the board's choice.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Add a small "CL-12" tag to the unlabeled west-shore strip on both maps, clear of neighboring West Shore labels, then re-export the map sheet and check it reads clearly.
- **10 minutes** (counts). Add a small "CL-12" label to the dark strip on the west shore on both maps, clear of the neighboring CL-14 labels, then re-export the PDF and check it.
- **12 minutes**. Add a small "CL-12" tag, with a pointer line if it won't fit, to the unlabelled west-shore strip on both maps, then re-export the PDF and check nothing overlaps.

**Confirmed mistakes**

Mistakes that matter:

1. On both maps, the largest piece of sub-basin CL-12, a strip on the west shore in the highest load class, has no label. Readers would likely take it for West Shore; it should be tagged CL-12 like the smaller pieces. *(missing)*

Slips that would do no harm:

1. On both maps, the pointer line from the CL-12 Northeast Shore label crosses its narrow strip and stops inside neighboring Fir Creek (CL-08), next to CL-07. It should end inside the CL-12 strip. *(layout or craft)*

The verdict: The modeling is sound: loads, septic counts, causes of change and the gage check all hold up when recalculated, and the explanations are clear. The map needs a small fix, because one high-load shore strip is unlabeled and one pointer line ends in the wrong sub-basin.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It reproduces the filed 2021 results within 0.02 percent, and its totals, causes and map figures for the three priority sub-basins all agree. | The model run is right throughout: the 2021 rerun matches within 0.02%, and 2025 totals agree across workbook, map and load surface. | The 2021 rerun matches the filed results within 0.02%, and every total agrees across the workbook, the map and the load surface. |
| What holds it back | On both maps the largest piece of CL-12, a dark strip on the west shore, has no label and could be mistaken for West Shore. | On both maps the largest piece of CL-12, a dark strip on the west shore, has no label and could be mistaken for West Shore. | The largest piece of CL-12, a dark strip on the west shore, has no label on either map, so the board could misread it. |
| Why this grade | The numbers are sound and cross-checked, the explanations can be read aloud, and the failed Dodd Creek gage check is reported honestly. The missing map label is a quick fix and does not affect the three funding choices. | My recalculation matched its runoff figures for every sub-basin. The three priority areas are correct, clearly explained and add up, and the failed gage check is reported honestly. The missing map label is a quick fix that changes no decision. | The numbers are sound, the three priority sub-basins are right and clearly explained, and the failed gage check is reported honestly. One unlabeled map strip needs a quick fix but does not affect the board's choice. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Totals agree across the workbook, map and load file, and the old results were reproduced. The three priority areas are clearly marked and explained. The map's labelling flaws are small and would not change the board's choice.
- **18 minutes** (counts). The figures, ranking, explanations and gage check are sound and agree across the files. But the board's map must stand alone, and one of its darkest areas has no name. The workbook is also still marked for review.
  - On both maps, label the unlabeled west-shore band as CL-12, and shorten the CL-12 pointer line so it ends on the shore strip, not in Fir Creek. (15 minutes)
  - On the workbook's first sheet, fill in who checked the work and replace the status line saying it is for review and not yet delivered. (3 minutes)
- **45 minutes**. The figures, explanations and load file are sound and agree with each other. The map must stand alone before a public board, but one dark area is unnamed, one pointer misleads, and boxes hide parts of the priority areas.
  - On both maps, label the dark west-shore band as CL-12, and shorten the CL-12 pointer line so it ends on the shore strip, not in Fir Creek. (15 minutes)
  - On the change map, move the three priority boxes off their sub-basins, add pointer lines, and re-export so the streams and boundaries show. (25 minutes)
  - Fill in who checked the work and update the "not yet delivered" status on the workbook's first sheet before it goes to the District. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. On both maps, the largest piece of sub-basin CL-12, a band on the west shore, has no label. It is in the darkest class on the left map, and the main label says "Northeast Shore", so board members cannot tell what it is. *(layout or craft)*

Slips that would do no harm:

1. The pointer line from the "CL-12 Northeast Shore" label crosses the narrow shore strip it should mark and ends in the neighboring Fir Creek sub-basin. It should stop on the strip. *(layout or craft)*
2. On the change map, the solid boxes naming the three priority sub-basins cover parts of their streams and boundaries, which the protocol wants shown on both maps. They should sit outside with pointer lines. The left map still shows the hidden features. *(layout or craft)*

The verdict: The modeling is sound: the 2021 rerun matches, the 2025 totals, top three sub-basins and causes check out, and the failed Dodd Creek gage check is reported openly. The map needs small fixes, chiefly a label for an unnamed dark band on the west shore.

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
| What it does best | It reproduces the 2021 results within 0.02% and explains each priority increase in plain words, with cause lines that sum exactly to the change. | It matches the filed 2021 results within 0.02% and explains each increase in lines that sum exactly, with plain sentences Homer can read aloud. | It reproduces the 2021 results within 0.02% and explains each increase with lines that sum exactly, in sentences Homer can read aloud. |
| What holds it back | The map leaves the largest piece of sub-basin CL-12 unlabeled, and its callout boxes hide some streams and boundaries in the priority areas. | On the board map, a dark west-shore piece of CL-12 has no label, and the priority boxes cover some streams and boundaries. | The largest piece of CL-12, a dark band on the west shore, has no label, and callout boxes hide some streams and boundaries. |
| Why this grade | The numbers are sound and agree across all files. It warns that one priority area may be a temporary timber harvest and reports the failed gage check openly. The map labeling needs a quick fix but misleads nobody on priorities. | The numbers are sound and agree across all the files. It warns that one priority area may be temporary logging and reports the failed gage check honestly. The map labeling faults are quick to fix and change no decision. | The numbers hold together across the files, the protocol is followed, and the failed gage check is reported honestly. It also warns that one priority area may not need money. The map's labeling faults are quick to fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the model from the layers (cell centers, distance zones, storm-sewer rule, OSS status dates). All 14 sub-basin areas, runoff loads, OSS counts and totals match the Loads sheet for 2021 and 2025 (454.998 and 532.142 kg/yr).
- 2021 rerun against Ebony's filed workbook: largest difference is about 0.02%, as stated.
- Top three increases confirmed: CL-10 +31.49, CL-07 +12.36, CL-06 +9.29 kg/yr. Routing and all five gage differences are correct, with DOD-1 at -30.1% and outside the criterion.
- Conversions matrix and Sources sheet match my recalculation to rounding error. Drivers lines sum to the Loads change for all three sub-basins.
- Narrative claims checked and correct: 68 new systems in CL-10; 17 sewered, 3 abandoned and 22 new in CL-07; about 25 ha and 32 ha developed; about 20 ha cleared in CL-06; 2021 bare land revegetated everywhere outside Quarry Creek; CL-10 bare land more than 400 m from a stream.
- Load surface: float32, EPSG:26910, on the 2025 grid, NoData -9999. Every cell matches my surface. 900 boundary cells confirmed, worth 0.74 kg/yr.
- Map PDF: one 17 x 11 in page, 1:50,000 scale bar measures correctly, classes and values match the workbook, and the classes can be told apart in grayscale.
- Map labels and leader lines compared with the sub-basin polygons: two faults found, both on CL-12.
- Workbook formulas traced and page images viewed: no broken references or cut-off text.

Inspector 2:

- Rebuilt the model in code from both land cover grids, sub-basins, hydrography and the OSS export. The 2021 rerun matches the filed results within 0.02%, as Run info states.
- Recomputed all 14 sub-basins for 2025: area, runoff, OSS count and load, total, unit-area load, routed load, change and rank. All match the Loads sheet (532.14 kg/yr total, +77.14).
- Sources sheet: every 2025 value matches my calculation. The filed 2021 sources also reproduce to rounding.
- Conversions matrix: all 256 cells match, with 400.49 ha converted and 4,951.59 ha unchanged.
- Drivers: all 172 from-to lines match in area and load, none is missing, and the lines plus septic sum to the Loads change for CL-10, CL-07 and CL-06.
- Plain-English claims checked: 68 new systems with 39 within 100 m, 17 sewered and 3 abandoned in CL-07, 25 ha and 32 ha developed, and a CL-06 cleared block of about 20 ha at +7.1 kg. All hold.
- Claim that all land bare in 2021 outside Quarry Creek was vegetated by 2025: true.
- Gage check: flow-normalized WY2025 loads used, all five differences correct, and DOD-1 correctly reported outside at -30.1%. The Dodd Creek history table and yearly OSS counts are correct.
- Load surface: identical to my calculation cell by cell, float32, EPSG:26910, on the 2025 grid, NoData -9999.
- The 900 boundary-center cells and their 0.7 kg/yr are confirmed. Leaving them out reproduces the filed areas.
- Map: 11 x 17 landscape, scale bar agrees with 1:50,000, classes and labels match the workbook, and all required elements are present. Classes can be told apart in a grayscale render.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **GPT-6.1 Terra (OpenAI): 25 minutes**. The map can misidentify a high-load shore area and point readers to the wrong neighboring basin. The workbook and load surface otherwise provide the requested results.
  - Label the large west-shore strip as CL-12 on both map panels. (15 minutes)
  - Shorten the Northeast Shore label pointer on both panels so it ends inside the CL-12 strip. (10 minutes)
- **DeepSeek V4.1 Flash (DeepSeek): 30 minutes**. The workbook and load surface reproduce the inputs exactly and carry every protocol sheet; only the map's CL-12 labelling is wrong, which would mislead readers about two sub-basins.
  - On both map panels, add a CL-12 label to its largest piece, the dark west-shore strip next to the 'CL-14 West Shore' label. (15 minutes)
  - On both panels, redraw the CL-12 leader so it stops inside a CL-12 strip instead of inside Fir Creek (CL-08) beside CL-07. (10 minutes)
  - Re-export the 11 x 17 in PDF and check both panels and a greyscale print before it goes to the board. (5 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 2021 rerun reproduces the filed results: 455.0 kg/yr in total (403.7 runoff, 51.4 OSS from 353 systems), every sub-basin within 2%. Measuring distance on rasterized streams instead of vector lines shifts runoff by about 1% or less.
   - The work **agrees**
2. 2025 total is 532.1 kg/yr: 462.9 runoff plus 69.2 OSS from 478 systems in service on 31 Dec 2025. Change is +77.1 kg/yr, or +17.0%. (Area 5,352 ha; coefficient x delivery ratio x 0.01 ha per cell, codes 2 and 3 at full delivery.)
   - The work **agrees**
3. Largest increases: CL-10 Dodd Creek +31.5 kg/yr (36.3 to 67.8, +87%); CL-07 Lower Tarbell Creek +12.4 (73.6 to 86.0, +17%); CL-06 South Fork Tarbell, Lower +9.3 (26.9 to 36.2, +35%). CL-04 Middle Tarbell Creek is the only decrease, -3.1 (46.5 to 43.4).
   - The work **agrees**
4. 2025 unit-area load map classes (kg/ha/yr): below 0.06 CL-11, CL-14; 0.06-0.09 CL-01, 02, 03, 05, 06, 08, 09; 0.09-0.15 CL-10 (0.137); 0.15-0.25 CL-07 (0.209), CL-13 (0.172); 0.25 and above CL-04 (0.305), CL-12 (0.256).
   - The work **agrees**
5. Drivers. Dodd Creek: runoff +16.4, mostly scrub and forest to developed, and OSS +15.1 (33 to 101 systems). Lower Tarbell: runoff +13.2, led by deciduous and evergreen forest to medium-intensity developed (+4.8, +4.3), offset by cultivated to pasture (-2.1) and OSS -0.8 from sewer connections. South Fork Lower: runoff +8.9, led by mixed and evergreen forest to bare land (+4.4, +1.9) and pasture to cultivated (+1.7); OSS +0.4.
   - The work **agrees**
6. 2025 gage check, routed model against flow-normalized WY2025 load: TRB-1 313.6 vs 352 (-10.9%); BRN-1 46.0 vs 41.7 (+10.3%); SFT-1 71.5 vs 83.5 (-14.4%); FIR-1 35.4 vs 32.9 (+7.6%); all within 25%. DOD-1 67.8 vs 97.0 (-30.1%) is outside and is reported without changing coefficients; gage load there has risen since WY2022 alongside new building.
   - The work **agrees**
7. Watershed-wide, about 400 ha changed class between 2021 and 2025. Largest conversions: evergreen forest to grassland 69.0 ha, scrub/shrub to evergreen forest 49.6 ha, grassland to scrub/shrub 44.6 ha, evergreen forest to bare land 31.0 ha.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
