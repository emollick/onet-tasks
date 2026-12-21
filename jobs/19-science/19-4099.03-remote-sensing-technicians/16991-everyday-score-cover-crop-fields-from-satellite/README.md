# Score cover crop fields from satellite imagery

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Technicians](../README.md) › everyday assignment for O\*NET task 16991

> **O\*NET task:** Integrate remotely sensed data with other geospatial data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Combine two satellite images with field boundaries, contracts, waterways and roadside checks to show which cost-share fields have a cover crop established. |
|:---|:---|
| Employer (invented) | Meridian Prairie Cooperative, Indianapolis, IN |
| To hand over | Scored GeoPackage field layer, Excel workbook and one-page 11x17 PDF map |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Teresa Gray, Hazel Fork Watershed Partnership  
> **To:** Jin Nakamura, Imagery Desk, Meridian Prairie Cooperative, Indianapolis <jnakamura@meridianprairie.coop>  
> **Date:** Friday, December 11, 2026  
> **Subject:** cover crop check, files attached (finally!)
>
> Hi Jin,
>
> Happy almost-Christmas! It's that time again. I need to know which of our cost-share fields actually have a cover crop up, because the board meets Thursday night the 17th and nobody gets a check until the fields are sorted.
>
> Tariq says he already pulled the satellite clips, so those are in the zip with his notes. From me you have our map file (fields, waterways and strips, subwatersheds), the contract register, our scoring rules, and the roadside checks. Chidi and Brenda drove those right before Thanksgiving, bless them, it was freezing.
>
> What I'd love back:
>
> 1. The field layer with the scores on it, as a GeoPackage, so I can drop it straight into our map. The column names are in the rules.
> 2. An Excel workbook with four tabs: all the active fields; a drive list of just the ones needing a visit, with a lat/long in each field that Chidi can paste into his phone; net acres by subwatershed and status; and the roadside checks next to your scores so we can see where they don't match. Some fields sit across a subwatershed line, so please split those acres where the line falls. The state grant report wants it that way.
> 3. A one-page map, 11x17 PDF, fields colored by status with their numbers on, over the December image if it looks decent. It's going on the wall at the meeting and then in the truck.
>
> Oh, and the folks who withdrew are still in the map file, I never got around to taking them out. Just skip them.
>
> Wednesday noon would be perfect. No write-up needed, I'll do the talking!
>
> Thank you thank you,  
> Teresa
>
> Teresa Gray  
> Program Coordinator, Hazel Fork Watershed Partnership

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Fall\_Cover\_Scoring\_Rules.docx](inputs/Fall_Cover_Scoring_Rules.docx) · Word document, 37 KB
- [HazelFork\_Enrollment\_PY27.gpkg](inputs/HazelFork_Enrollment_PY27.gpkg) · map data, 116 KB
- [PY27\_Contract\_Register.xlsx](inputs/PY27_Contract_Register.xlsx) · Excel workbook, 9 KB
- [S2\_clips\_T16TEK.zip](inputs/S2_clips_T16TEK.zip) · ZIP archive, 2.6 MB
- [roadside\_checks\_Nov2026.csv](inputs/roadside_checks_Nov2026.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HazelFork\_PY27\_fall\_cover\_check.xlsx](output/HazelFork_PY27_fall_cover_check.xlsx) · Excel workbook, 22 KB
- [HazelFork\_PY27\_fall\_cover\_map\_11x17.pdf](output/HazelFork_PY27_fall_cover_map_11x17.pdf) · PDF, 3.6 MB
- [HazelFork\_PY27\_fall\_cover\_scores.gpkg](output/HazelFork_PY27_fall_cover_scores.gpkg) · map data, 56 KB

HazelFork\_PY27\_fall\_cover\_map\_11x17.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HazelFork_PY27_fall_cover_map_11x17.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Hi Teresa,
>
> The scored field layer, the workbook and the wall map are ready. Of your 46 active fields, 28 have a cover up and 18 need a visit before the board can sort them.
>
> | Status | Fields | Net acres |
> |---|---|---|
> | Established | 28 | 1,572.9 |
> | Partial | 8 | 533.6 |
> | Not established | 6 | 419.9 |
> | No clear look | 4 | 301.8 |
> | **Total** | **46** | **2,828.2** |
>
> **Before Thursday**
> - **No clear look:** 8A, 18B, 29A and 30A were too cloudy to score under your rules. 29A is oats and radish, so only the November image counts. Chidi should look for dead tops there, not green.
> - **Late seeding:** 13A, 14B and 28A came out Not established, but they were only seeded November 4–7. Small seedlings may not show from space yet. The register also has 28A waiting on its seed ticket.
>
> **Roadside checks:** 13 of 16 match. These three don't, and no status was changed because of them:
> - **7B** was called Thin but scores Established at 92%. The road side is the thinner part, and Chidi noted he couldn't see the back.
> - **23A** was called Thin but scores Not established at 29%. The stop faces the better south end, and the north half shows nothing.
> - **9B** was called Good but scores Partial at 56%. The image shows no cover near that stop on either date. Could you ask Brenda whether she was looking at 9B? It's on the drive list either way.
>
> **Using the files**
> - **Drive list:** The pins sit well inside each field, not at a gate. I put the stops in a short straight-line order that ignores roads, so Chidi should adjust it.
> - **Subwatershed acres:** 14 fields cross a line, and their acres are split where it falls.
> - **Map:** The December image is clear except for cloud over the northeast corner, so I used it in gray to let the status colors stand out. Print at 100% on 11x17 to keep the scale true.
> - **Withdrawn fields:** 24A and 26A are left out of everything.
>
> Files are in output/:
> - HazelFork_PY27_fall_cover_scores.gpkg
> - HazelFork_PY27_fall_cover_check.xlsx
> - HazelFork_PY27_fall_cover_map_11x17.pdf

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

- **Nothing**. All three pieces are there. Recalculating every field from the satellite images gave the same scores and acres, bar rounding. Withdrawn fields are left out, phone pins fall inside their fields, and the map is clear enough for the wall.
- **Nothing** (counts). I recalculated every field's acres, cloud check, cover and status from the original images, and all matched. The map layer, four-tab workbook and wall map are complete, follow the board's rules and can be used now.
- **Nothing**. Recalculating every field from the satellite images and map files gave the same acres, cover percentages and statuses. All visit pins fall inside their fields, withdrawn fields are left out, and the map is clear enough for the wall.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 46 active fields are scored correctly under the board's rules, and the map layer, workbook and wall map agree with each other. Recalculating from the satellite images and boundaries gave the same statuses, acres and visit list; nothing needs fixing before the meeting.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every field is scored correctly to the board's rules, and the drive list tells staff where in each field to look. | It applies every scoring rule correctly, including the oats and radish image date, and gives a drive list that tells Chidi where to look. | Applies every scoring rule correctly, including image choice, reflectance offset and cloud limits, and carries the same figures through layer, workbook and map. |
| What holds it back | The map's grey backdrop is dull and its notes are small for a wall, and drive pins sit mid-field rather than at access points. | The map's gray backdrop and solid field colors hide most of the December image, and no roads are named for truck use. | The 9B roadside mismatch is left as a question for Brenda, and the muted grey backdrop gives little ground detail for use in the truck. |
| Why this grade | All three files are ready to use, with no errors found that matter. It handles cloud, winter-killed covers and split acres correctly, and explains each roadside mismatch, which most professionals would leave for the client to work out. | All three files are ready to use, testing found no mistake that matters, and totals agree across them. Explained roadside mismatches, viewing hints and a clear wall map go beyond what most technicians would hand in. | All three items are ready to use and testing found no errors that matter. The drive list says what to look for in each field, and roadside mismatches are explained, which most professionals would not add. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every field's acres, cover score, status and watershed split from the original files, and all matched. The map, drive list and roadside comparison are complete and clear, and the doubtful fields are flagged.
- **Nothing** (counts). I recalculated every field's acres, cloud check, cover score and status from the original images, and they match. The map, drive list and subwatershed acres are complete and clear, and the doubtful fields are flagged honestly.
- **Nothing**. I recalculated every field's acres and cover score from the original map and satellite images, and they matched. The map, workbook and field layer are complete, follow the board's rules, and clearly flag the doubtful fields.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 46 active fields are scored correctly under the partnership's rules, and the acres, visit pins, roadside comparison and wall map hold up when recalculated from the source files. Nothing was found wrong; the cautions about cloud and late seeding are sound and useful.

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
| What it does best | Every field's acres, image choice, cover percentage and status matches an independent recalculation from the satellite images and the board's scoring rules. | Applies every scoring rule correctly, including winter-kill dates, cloud limits and waterway removal, so the layer, workbook and map all agree. | Every field is scored exactly to the board's rules, and the acres agree across the map layer, workbook, wall map and message. |
| What holds it back | Drive-list pins sit inside the fields rather than at road access, and the stop order ignores roads, so Chidi must adjust the route. | The wall map's solid colors and gray backdrop hide most of the December image inside the fields. | The December image is shown only as a soft gray backdrop, so the wall map gives little sense of the actual ground. |
| Why this grade | All three files are ready to use. Scores recalculated correctly for all 46 fields, the wall map reads easily, and the message flags the doubtful fields and roadside mismatches the board should know about before paying. | All three files are ready to use, close testing found no important errors, and the drive list and mismatch notes tell staff what to check. Most professionals would deliver the numbers with less field guidance and more slips. | All three files are ready to use and no mistake that matters was found. It also explains the roadside mismatches, flags late-seeded fields and tells the driver what to look for, which most professionals would skip. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-scored all 46 active fields from the source files (net area, 15 m pull-in, cloud and shadow mask, -1000 offset, winter-kill image rule): net acres, image date, % usable, % cover, status and visit flag all match, no differences.
- Checked cover types against the image rule: oats, radish and oats/radish fields use only Nov 12; rye/radish mixes are treated as overwintering; correct.
- Withdrawn fields 24A and 26A are absent from the GeoPackage, workbook and map; correct.
- GeoPackage: EPSG:2966, the seven required columns, 46 features, field boundaries unchanged from the input, blanks for X fields as the rules ask; correct.
- Subwatershed split redone by overlay: the same 14 fields cross a line and the splits agree to about 0.1 ac. Totals add the one-decimal figures, as the tab says (2,828.2 against 2,828.06 unrounded), which is a stated rounding choice.
- Workbook formulas (SUMIFS, COUNTIF, SUM, match test) point to the right ranges, and the totals agree with the map and message.
- Drive list: all 18 pins fall inside the right field, off the waterways and at least 135 m from an edge. The stop order is the true shortest straight-line route (21.74 km).
- Drive list half-field percentages recomputed: they agree within a few points, depending on where the field is halved.
- Roadside tab checked against the CSV: all 16 rows copied correctly and 13 of 16 match. The 7B (77% near the stop, 94% elsewhere), 9B (0% near the stop on both dates) and 23A (47% south, about 0% north) explanations hold up.
- Map: one 11x17 page, scale bar measures 1:24,000, colors, labels and legend counts match the scores, fields line up with the December image, and all numbers are readable.
- Message claims on late seeding dates, 28A's seed ticket, cloud-affected fields and the December backdrop were checked against the inputs; all true.

Inspector 2:

- Rebuilt all 46 scores from the raw bands under the rules (net area, 15 m pull-in, cloud mask, -1000 offset, NDVI 0.30, 70% usable). Image date, % usable, % cover and status match on every field.
- Recomputed net acres from field boundaries less waterways and strips. All 46 match to one decimal; the unrounded total is 2,828.06 against 2,828.2 reported, which is rounding only.
- Split fields on the subwatershed lines. The same 14 fields cross, and acres agree within 0.1; small last-digit adjustments make the parts add up.
- Checked winter-kill handling: 11B, 15B, 16A, 21A and 25A use Nov 12 and 29A is No clear look. The rye/radish mixes are correctly treated as overwintering.
- Checked cover, seeding date, method and notes against the register. All match, and withdrawn 24A and 26A are left out of the layer, workbook and map.
- Opened the GeoPackage: EPSG:2966, 46 MultiPolygon features, columns as the rules name them, blank dates and cover for X, boundaries identical to the source, integrity check passes.
- Plotted the 18 drive-list pins. Each falls in the right field, off the waterways, at least 135 m from any edge. My route check found no shorter order by reversing stretches.
- Recomputed the half-field cover figures in the drive list. They agree within about 3 points, depending on where the halves are cut, and the direction is right each time.
- Compared the roadside tab with the CSV: 13 of 16 match. The 7B (77% near the stop, 94% elsewhere), 9B (0% near the stop on both dates) and 23A explanations hold up.
- Traced the workbook formulas (SUMIFS, COUNTIF, sums, match tests). Ranges and totals are correct.
- Checked the map: one page, 11x17, scale bar measures 1:24,000, all 46 fields labelled with the right status, legend counts and acres agree with the workbook, labels readable.
- Checked the message against the files. Counts, acres, field lists, seeding dates and the seed-ticket note are all correct.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 46 active fields are scored (48 in the map file less withdrawn HF27-024A and HF27-026A); total net acres about 2,828.1 (boundary less perennial cover, EPSG:2966 sq ft / 43,560).
   - The work **agrees**
2. Status counts and net acres: Established 28 fields / about 1,572.7 ac; Partial 8 / 533.7; Not established 6 / 419.9; No clear look 4 / 301.8. Uses NDVI >= 0.30 on (DN-1000)/10000 reflectance, 15 m pull-in, SCL mask.
   - The work **agrees**
3. Partial: 002B (63%), 009B (56%), 010A (62%), 011A (66%), 019A (63%), 021B (68%), 022A (60%), 031A (62%). Not established: 003A (7%), 013A (14%), 014B (17%), 017B (11%), 023A (29%), 028A (6%).
   - The work **agrees**
4. No clear look: 008A (best image 61% usable, 12 Nov), 018B and 030A (about 0% on both dates), 029A (oats/radish, 1% usable on 12 Nov; the clear 2 Dec image is not allowed for winter-kill covers). Percent cover and image date are blank for these.
   - The work **agrees**
5. Scored from the 12 Nov image: winter-kill fields 011B, 015B, 016A, 021A and 025A (all Established), plus 018A (74% usable, Established) and 022A (Partial), which were under cloud on 2 Dec. All other scored fields use 2 Dec.
   - The work **agrees**
6. Drive list is the 18 fields with status P, N or X, each with a WGS 84 point that falls inside the field.
   - The work **agrees**
7. Net acres by subwatershed, split at the line (E / P / N / X, total): Headwaters Hazel Fork 330.6 / 192.6 / 67.2 / 227.8, 818.3; Bledsoe Run 386.3 / 152.4 / 132.4 / 0, 671.2; Ross Ditch-Hazel Fork 855.7 / 188.6 / 220.3 / 74.0, 1,338.6.
   - The work **agrees**
8. Roadside comparison: 13 of 16 stops match. Mismatches: 007B (Thin vs Established, 92%), 009B (Good vs Partial, 56%), 023A (Thin vs Not established, 29%). Roadside looks do not change a status.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
