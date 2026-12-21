# Divide two pivot fields into management zones

[All jobs](../../../README.md) › [Science](../../README.md) › [Precision Agriculture Technicians](../README.md) › everyday assignment for O\*NET task 18284

> **O\*NET task:** Divide agricultural fields into georeferenced zones, based on soil characteristics and production potentials.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Split two irrigated silage fields into high, medium and low production zones using soil and yield data, and deliver zone files plus a map page for each. |
|:---|:---|
| Employer (invented) | Salmon Tract Dairies, Farming Division, Twin Falls, ID |
| To hand over | Two georeferenced zone files (zipped shapefile or GeoJSON) and a two-page PDF of field maps |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#hollister-farm** · Friday, January 16, 2026
>
> **Denise Kaplan** 8:42 AM  
> Morning Anthony! Hope the roads were kinder to you than they were to me. I have a zone job for you when you get a minute. HL-07 and HL-12 are the last two Hollister pivots without management zones, and I'd love to have them in before the spring plan meeting on Thursday the 22nd.
>
> **Denise Kaplan** 8:44 AM  
> Could you split each one into our usual three zones, A, B and C? I'm after the two zone files, ready to load into the farm platform (zipped shapefile or GeoJSON, either is fine), and a PDF with one map page per field. Laura's standard is in the folder and covers the attributes and the map page.
>
> **Kwame Valdez** 8:51 AM  
> Thanks for doing these, Anthony. My guys will be running the spreader off them in March, so nice big shapes please 🙂 I put what I remember about both fields in the history workbook. The pivot breakdown in '24 and the old manure pad on 07 are in there.
>
> **Nicholas Young** 8:58 AM  
> Veris files are straight off the logger from October. My depth probes are in the history workbook too, last tab.
>
> **Deepa Williams** 9:05 AM  
> No need to put any rates on them, I'll do that once the zones are in. It does help me a lot to know *why* a piece is a C, so please fill in the SOIL_LIM column for each one.
>
> **Denise Kaplan** 9:07 AM  
> Folder has the boundaries, yield for 2023 to 2025, Veris, soil survey, field history and the standard. If you can get it all to me by end of day Wednesday, I'll have time to load it before the meeting. Thank you so much, you're a lifesaver!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Hollister\_field\_boundaries.geojson](inputs/Hollister_field_boundaries.geojson) · map data, 18 KB
- [Hollister\_field\_history.xlsx](inputs/Hollister_field_history.xlsx) · Excel workbook, 9 KB
- [Hollister\_soil\_survey\_clip.geojson](inputs/Hollister_soil_survey_clip.geojson) · map data, 12 KB
- [Hollister\_yield\_2023-2025\_15m.csv](inputs/Hollister_yield_2023-2025_15m.csv) · CSV table, 570 KB
- [PA-04\_Zone\_Layer\_Standard.pdf](inputs/PA-04_Zone_Layer_Standard.pdf) · PDF, 4 KB
- [Veris\_HL-07\_20251028.csv](inputs/Veris_HL-07_20251028.csv) · CSV table, 220 KB
- [Veris\_HL-12\_20251029.csv](inputs/Veris_HL-12_20251029.csv) · CSV table, 197 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HL07\_ZONES\_2026.geojson](output/HL07_ZONES_2026.geojson) · map data, 20 KB
- [HL12\_ZONES\_2026.geojson](output/HL12_ZONES_2026.geojson) · map data, 13 KB
- [Hollister\_zone\_maps\_2026.pdf](output/Hollister_zone_maps_2026.pdf) · PDF, 58 KB

Hollister\_zone\_maps\_2026.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Hollister_zone_maps_2026.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Hollister_zone_maps_2026.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Denise, the zones for HL-07 and HL-12 are done: one GeoJSON per field, ready to load, and a PDF with one map page per field. They fill the boundaries exactly and meet Laura's size and width rules. I couldn't test the platform import from here.
>
> | Piece | Acres | Yield index | Deep EC (mS/m) | SOIL_LIM |
> |---|---|---|---|---|
> | HL07-A1 | 33.0 | 116 | 44.4 | Deep silt loam, no limit |
> | HL07-B1 | 55.2 | 101 | 33.7 | Silt loam, hardpan at 33-39 in |
> | HL07-C1 | 22.3 | 80 | 20.2 | Shallow to rock, 14-25 in |
> | HL07-C2 | 7.8 | 83 | 27.0 | White lime at surface, topsoil 4-5 in |
> | HL12-A1 | 29.4 | 113 | 43.6 | Deep silt loam, no limit |
> | HL12-B1 | 50.0 | 102 | 33.4 | Silt loam, hardpan at 38-39 in |
> | HL12-C1 | 19.3 | 81 | 20.7 | Shallow hardpan, 15-21 in |
> | HL12-C2 | 7.0 | 83 | 25.9 | White lime at surface, topsoil 4-5 in |
>
> **What I left out or handled differently**
> - **HL-07, 2024 yield:** I left the whole year out. The stretch that dried up while the pivot was down covers about a quarter of A1, and it would have marked good ground as poor. Outside that stretch, 2024 agrees with the other two years.
> - **HL-07, old manure pad:** I left out the Veris readings there because they show salt, not soil. The pad is nearly all in B1. With those readings in, B1's deep EC would be 35.9.
> - **HL-12, 2023 split year:** I indexed corn and triticale each to its own average, as the standard says. That pulls A1 and C1 toward 100. On 2024 and 2025 alone they come out at 117 and 77, and the zone lines barely move.
>
> **For each of you**
> - **Deepa:** The two C pieces in each field are low for different reasons, so they may not want the same treatment. I'd also pull a soil sample on the old pad before setting manure rates there.
> - **Kwame:** Every field has just four big pieces. On HL-07 I ran A1 and C2 out to the field edge, about 2 acres in all, so you don't get strips under 120 ft.
> - **Laura:** I used 2026 in the file names, taking it as the year the zones are made. If you meant the last crop year, change it to 2025 in the file name and in the "name" line at the top of each file.
>
> The maps are dated January 16, 2026.
>
> Files are in output/:
> - HL07_ZONES_2026.geojson
> - HL12_ZONES_2026.geojson
> - Hollister_zone_maps_2026.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The zones fill both fields exactly, acres and averages match the source data, every soil probe agrees with its zone, and the misleading 2024 and manure-pad readings were left out. The files and maps follow the farm's standard.
- **Nothing** (counts). The zones fill both fields exactly, match the soil probes and yield records, and follow the farm's standard. Recalculated acres and averages agree with the files. The misleading 2024 yields and salty manure-pad readings were left out.
- **Nothing**. The zones fill both fields exactly, with no gaps or overlaps. Acres, yield and soil readings matched my recalculation, probes agree with each zone, misleading data was left out, and both maps follow the farm's standard.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: Both zone files fill their fields exactly, follow the farm's standard and match the yield, soil and probe data. The drought-hit 2024 yield and the salty manure pad readings were handled correctly. The maps are clear, and I found nothing wrong.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Zones fill each boundary exactly, match yield, soil and probe evidence, and correctly leave out the 2024 breakdown and the salty manure pad readings. | Zones fill both fields exactly, match every soil probe, and leave out the misleading 2024 drought yield and salty manure pad readings. | Zones fill each boundary exactly, agree with every depth probe, and leave out the misleading 2024 yield and salty manure-pad readings. |
| What holds it back | No short cover note explains borderline choices, such as why the old manure pad ground sits mostly in B. | It does not mention that indexing HL-12's split 2023 crops separately slightly understates the north and flatters the south. | It comes with no short note on judgment calls, such as how the line across the old manure pad was placed. |
| Why this grade | I recomputed the acres, yield and soil readings and they matched. Misleading data was left out, the shapes are large and smooth for the spreader, and the files and wall maps follow the farm's standard. | Both zone files are ready to load, and my recalculated acres, yield and soil readings matched. Bad data was spotted and left out, shapes are large and smooth for the spreader, and the maps are clear. | I recomputed acres, yield index and soil readings, and they match. The files meet the farm's standard, the bad data was left out and explained, and the maps are clean enough to hang in the cab. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The zones fill both fields exactly, acres, yield and soil readings match the source data, every depth probe agrees with its zone, and the maps carry everything the standard asks for. Judgement calls are clearly explained.
- **Nothing** (counts). Both zone files fill the field boundaries exactly, follow the farm's standard, and their acres, yield and soil figures match the source data. The maps are complete and clear, and the judgement calls are sound and explained.
- **Nothing**. Both zone files fill the field boundaries exactly, follow the house standard, and their acres, yield and soil readings match the source data when recalculated. The maps are complete, and the known problem data was sensibly handled and explained.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: Both fields are split into sensible high, medium and low zones that fill the boundaries, match the yield and soil evidence, and follow the farm's standard. The drought-hit 2024 yield and salty manure pad are handled correctly and explained; no real mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches the pivot breakdown, salty manure pad and split-crop year, and handles each so the zones describe the soil rather than one season. | Spots the season and salt distortions in the data, leaves them out, and still delivers exact, rule-compliant zones with a correct reason for each piece. | Clean, spreader-friendly zones that match the soil, yield and probe data, with the misleading 2024 yield and manure-pad readings correctly left out. |
| What holds it back | The platform import was not tested, and B1's narrow strip along HL-07's east edge is a little awkward for a spreader. | The platform import was not tested, and the year in the file names is left for Laura to confirm. | The platform import was not tested, and the file-name year is left for Laura to confirm. |
| Why this grade | My checks matched the acres, yield and soil readings, and the zones fill both fields exactly. Misleading data was removed and explained, the shapes suit the spreader, and the maps are clean. Few professionals would be this careful. | My recalculation matched the acres, yield and soil readings almost exactly. Zones fill the fields, every depth probe fits its zone, misleading data was excluded and explained, and the maps are ready for the wall. | Both zone files fill the fields exactly, and acres, yield and soil readings held up when recalculated. It avoids the traps in the data, explains each poor area, and the maps are ready to print. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Geometry against the boundary file in EPSG:26911: gaps, overlaps and outside area all about 0 m2; all pieces valid; the rock outcrop stays cut out
- Acres recomputed for all 8 pieces: all match to 1 decimal, and totals of 118.3 and 105.7 and the percents are right
- Yield index recomputed by crop and year (HL-07 2023 and 2025; HL-12 all years with the split crops): all 8 match
- Deep EC recomputed without negative readings: 7 pieces match; HL07-B1 gives 35.9 with the pad in and about 33.7-33.9 with it out, as the message says
- 120 ft width and 3 acre size: only small slivers at tips against the field edge fall under 120 ft; the narrowest A1-C1 neck is about 127 ft; the smallest piece is 7.0 ac
- Zone lines drawn over yield, Veris, elevation and soil survey: they follow the patterns and are smooth, with no stair steps
- SOIL\_LIM against the probes inside each piece: depth ranges and causes all match, and all text is under 40 characters
- Attribute names, types, zone IDs, largest piece as 1, file names and WGS84 coordinates: all meet PA-04
- Message claims: the dry sector is 24% of A1; 2024 agrees with the other years outside it; the pad is about 94% in B1; HL-12 A1 and C1 are 117 and 77 without 2023: all hold
- Map pages: letter landscape, with north arrow, correct scale bar, date, pivot point, table, labels and layers note all present and readable

Inspector 2:

- Geometry: in EPSG:26911 the pieces fill both boundaries exactly (no gaps, overlaps or area outside), the rock outcrop stays cut out, and all polygons are valid.
- Acres: all eight piece areas recompute to the stated figures, and the totals of 118.3 and 105.7 ac match the boundary file. The percent-of-field tables are right.
- Size and width: the smallest piece is 7.0 ac. A 120 ft opening test found only tiny tapers where zones meet the edge or each other, and the lines are smooth.
- Yield index: recomputed from the 15 m cells by crop and year. All eight values match, including the HL-12 2023 split year, and the 2024-25-only values of 117 and 77 also match.
- HL-07 2024 yield: the 195-250 degree dry stretch covers 25% of A1, and outside it 2024 correlates with 2023 and 2025 at about 0.82, as the message says.
- Deep EC: recomputed with negative readings and the manure pad removed. All eight values match within rounding, and B1 with the pad left in is 35.9, as stated.
- SOIL\_LIM: every depth probe was placed in its zone. All depth ranges and reasons match the probes, and every entry is within 40 characters.
- Zone placement: plotted over the yield and EC maps, the lines follow the high and low ground in both fields.
- Attributes and files: field names, ZONE\_ID format, largest-piece numbering, WGS84 coordinates and file naming follow PA-04.
- Map pages: letter landscape, one per field, with pivot point, north arrow, correct scale bar, date, acres table and layers note. All text is readable and matches the GeoJSON.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Field totals that the zones must fill exactly, in EPSG:26911: HL-07 = 118.3 ac with the rock outcrop cut-out left out; HL-12 = 105.7 ac. From the boundary file.
   - The work **agrees**
2. HL-07 zones: A about 30 ac (reasonable methods give 29-33), one piece in the swale across the south and southeast; B about 59 ac (56-62); C about 29 ac (27-31). Equal-area thirds drift to about 37/43/39, a weaker fit to the natural breaks.
   - The work **agrees**
3. HL-07 C is two pieces: about 22 ac wrapped around the rock outcrop northwest of the pivot (yield index about 80, deep EC about 20-22; probes hit rock at 14-25 in; soil unit 141 Trevino-Rock outcrop, shallow over basalt) and about 7 ac on the northeast knob (index about 82, EC about 27; white lime at surface, eroded Portneuf, unit 98).
   - The work **agrees**
4. HL-12 zones: A about 29 ac (27-31), along the lateral on the north side; B about 50 ac (48-53); C about 26 ac (25-28). Again thirds would give about 35/37/35.
   - The work **agrees**
5. HL-12 C is two pieces: about 19 ac on the south-southwest (index about 81, deep EC about 21; solid hardpan at 15-21 in, unit 77 Minveno) and about 7 ac on the east knob (index about 82, EC about 26; lime at surface, unit 98 eroded Portneuf).
   - The work **agrees**
6. HL-07 2024 yield is left out (or corrected) between about 195 and 250 degrees from the pivot point, because the July breakdown dried it up. The southwest end of the A zone lies in that sector: 2023 and 2025 yields, EC and probe 07-P10 (48+ in) show it is high-potential ground, so it stays A.
   - The work **agrees**
7. The old manure pad on the east edge of HL-07 (about 3.5 ac near 42.38225, -114.60994) reads high on EC from salt, while yield there is about average. It belongs in B, not A. Leaving the pad in lifts mean B deep EC from about 34 to 36 mS/m.
   - The work **agrees**
8. Yield is indexed to the mean of each crop and year. In HL-12 2023 the corn part (mean 33.7 t/ac) and triticale part (mean 10.8 t/ac) are indexed separately; otherwise a false break runs east-west just south of the pivot and A grows to about 38 ac. Resulting index: HL-07 A about 117, B 102, C 80; HL-12 A about 113, B 102, C 82.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
