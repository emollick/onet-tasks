# Map 2025 corn yields for two fields

[All jobs](../../../README.md) › [Science](../../README.md) › [Precision Agriculture Technicians](../README.md) › everyday assignment for O\*NET task 20874

> **O\*NET task:** Analyze data from harvester monitors to develop yield maps.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Clean and calibrate raw combine monitor data for two Nebraska corn fields, then produce a finished yield map and a cleaned point file for each. |
|:---|:---|
| Employer (invented) | Heartwell Beef Company, Feedyard Farms, Grand Island, NE |
| To hand over | Two one-page yield maps (PDF) and two cleaned point files (CSV) |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cynthia Freeman <cfreeman@heartwellbeef.com>  
> **To:** Jonathan Simmons <jsimmons@heartwellbeef.com>  
> **Date:** Tuesday, May 12, 2026, 10:52 AM  
> **Subject:** 2 yield maps still missing from last fall: 14NW and 22SE
>
> Jonathan,
>
> Between meetings so this is quick. 14NW and 22SE never got yield maps last fall because the card out of the rental combine went missing. Janice found it yesterday, so we finally have both machines.
>
> Can you work up both fields from the raw monitor data? I need, for each field:
>
> - the finished yield map, one page, PDF
> - the cleaned, calibrated point file, CSV
>
> So four files total. Follow YM-03 for layout, legend, columns and file names.
>
> C2 was the rental and nobody ever calibrated it, and George says C1 was off too in the wet corn. Don't trust either one as is. Arthur got me the Yard 4 scale log, and the trucks were kept separate by combine, so you can tie each machine to its own loads. 09SW is in that log too. That's the custom crew, ignore it, it's already mapped.
>
> Read George and Richard's field notes before you start cutting points. Some of the ugly spots are real.
>
> These go to Andrea Roberts for the nutrient plan files. She'll have them up on the screen Thursday morning with Timothy and the agronomy group, and the points get loaded for this year's work after that. So they need to be right and they need to stand on their own, I won't be in the room to explain them.
>
> Back to me by end of day Wednesday please. No write-up needed, just put how you processed it in the box on the map.
>
> Thanks,  
> Cynthia
>
> Attached:  
> 14NW_2025_corn_yield_raw.csv  
> 22SE_2025_corn_yield_raw.csv  
> Field_boundaries_WGS84.geojson  
> Yard4_scale_log_2025_corn.xlsx  
> Harvest_field_notes_14NW_22SE.docx  
> YM-03_Yield_Map_Standard.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [14NW\_2025\_corn\_yield\_raw.csv](inputs/14NW_2025_corn_yield_raw.csv) · CSV table, 1.5 MB
- [22SE\_2025\_corn\_yield\_raw.csv](inputs/22SE_2025_corn_yield_raw.csv) · CSV table, 916 KB
- [Field\_boundaries\_WGS84.geojson](inputs/Field_boundaries_WGS84.geojson) · map data, 18 KB
- [Harvest\_field\_notes\_14NW\_22SE.docx](inputs/Harvest_field_notes_14NW_22SE.docx) · Word document, 38 KB
- [YM-03\_Yield\_Map\_Standard.pdf](inputs/YM-03_Yield_Map_Standard.pdf) · PDF, 5 KB
- [Yard4\_scale\_log\_2025\_corn.xlsx](inputs/Yard4_scale_log_2025_corn.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [14NW\_2025\_corn\_yield\_clean.csv](output/14NW_2025_corn_yield_clean.csv) · CSV table, 1.1 MB
- [14NW\_2025\_corn\_yield\_map.pdf](output/14NW_2025_corn_yield_map.pdf) · PDF, 58 KB
- [22SE\_2025\_corn\_yield\_clean.csv](output/22SE_2025_corn_yield_clean.csv) · CSV table, 680 KB
- [22SE\_2025\_corn\_yield\_map.pdf](output/22SE_2025_corn_yield_map.pdf) · PDF, 46 KB

14NW\_2025\_corn\_yield\_map.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="14NW_2025_corn_yield_map.pdf, page 1" width="420"></a>

22SE\_2025\_corn\_yield\_map.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="22SE_2025_corn_yield_map.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Cynthia,
>
> 14NW and 22SE are done: a one-page map and a cleaned, calibrated point file for each. Both map averages land well inside the 3% limit against the Yard 4 scale.
>
> | Field | Map average, dry bu/ac | Scale average, dry bu/ac | Scale dry bushels | Delivered moisture | C1 factor | C2 factor | Points kept |
> |---|---|---|---|---|---|---|---|
> | 14NW | 231.7 | 232.0 | 28,095 | 27.6% | 0.9441 | 1.1203 | 14,477 of 15,672 |
> | 22SE | 204.5 | 204.6 | 15,141 | 16.8% | 1.0186 | 1.0941 | 8,848 of 9,527 |
>
> - **Calibration:** You were right about both machines. In the wet corn, C1 read about 6% high and C2 about 11% low. After George's October 3 calibration, C1 was within 2% on 22SE, while C2 was still about 9% low. With each machine tied to its own loads, I see no step where one machine's ground meets the other's.
> - **Scale log:** I left out ticket 41889 on 14NW. It was voided and replaced by 41890.
> - **Real low spots, left in:** These are the sand streak and thin outside round on 14NW, and the wet hole on 22SE. All three are labeled on the maps. I used no low or high yield cutoff.
> - **Partial heads:** I corrected the swath width on these and kept the points.
>   - The 10-row strip on 14NW and the 8-row pass on 22SE use the widths in the field notes.
>   - The notes gave no row counts for the far west and far east passes on 14NW. I worked those out from pass position, and did the same where passes run into the outside rounds. This affects 69 points.
>
> **Please check before you forward them:** The maps show Jonathan Simmons as preparer, since your request went to him, and May 13, 2026 as the date. Tell me if either should change.
>
> Files are in output/:
> - 14NW_2025_corn_yield_map.pdf
> - 14NW_2025_corn_yield_clean.csv
> - 22SE_2025_corn_yield_map.pdf
> - 22SE_2025_corn_yield_clean.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | 1 hour 30 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Both combines are correctly matched to the truck scale, field averages agree within 0.2%, and real crop damage stays in. The 25-foot offset is under one machine width and barely changes the maps or acres.
- **Nothing** (the middle answer). Both maps match the truck scale weights, follow the company standard and keep the real bad spots. The 25-foot position offset shifts mapped yields by only about 2 bushels an acre, too little to alter nutrient planning.
- **Nothing**. Both maps match the truck scale weights, follow the company standard and keep the real crop damage. The 25-foot position offset barely changes the mapped yields or acres, and the two wrongly deleted points change nothing visible.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **75 minutes**. Move every yield reading in both fields back about 4 seconds along its pass, recheck trimmed pass ends, then redo both point files, maps, figures and processing notes.
- **1 hour 30 minutes** (counts). Confirm the leftover delay, move each yield reading back about 4 seconds along its pass, then redo the cleaning, both point files and both maps, and state the correction.
- **1 hour 30 minutes**. Match each grain reading to the spot cut 4 seconds earlier in both fields, redo the cleaning and yields, then reissue both point files and maps stating the correction.

**Confirmed mistakes**

Mistakes that matter:

1. Yields in both fields are plotted about 25 ft past where the corn was cut, because roughly 4 seconds of grain delay remains. The 14NW sheet uses that delay for swath widths, yet neither sheet corrects point positions or warns of the offset. *(reasoning or advice)*

Slips that would do no harm:

1. On 14NW, two good full-width points were deleted as "less than half a head of corn". They were normal mid-pass readings, misjudged because the GPS had jumped 4 seconds earlier. They should have been kept; the map does not visibly change. *(fact or figure)*

The verdict: Calibration, scale totals, averages, legend and cleaning are sound, and the real low spots were kept. The one notable flaw is that yields sit about 25 ft past where the corn was cut, which blurs sharp edges but barely changes averages or acres.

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
| What it does best | Each combine is correctly calibrated to its own scale loads, and both map averages land within 0.2% of the scale. | Each combine is calibrated to its own scale loads, and the field averages land within 0.2% of the bushels actually weighed. | Each combine is calibrated to its own scale loads, and both map averages land within 0.2% of the yard scale. |
| What holds it back | Yields plot about 25 feet past where the corn was cut, and neither sheet corrects this or warns about it. | Yields sit about 25 feet past where the corn was cut, and neither map corrects this or warns about it. | Yields sit about 25 feet past where the corn was cut, and neither sheet corrects this or warns about it. |
| Why this grade | Calibration checks out against the scale tickets, real crop damage is kept, machine errors are removed and partial widths fixed. The 25-foot shift is real but small at field scale, and most technicians would miss it too. | All four files follow the company standard, match the scale weights, keep the real poor spots and explain the cleaning clearly. The 25-foot shift is a real miss, but small at field scale, and many technicians would miss it too. | Both maps follow the company standard, match the scale tickets, fix the partial strips and keep the real bad spots. The 25-foot shift is real but small at field scale, and most technicians would miss it too. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both maps and point files match the scale tickets, follow the company standard and keep the real low spots. Yields recompute correctly. The two small misstatements, a 0.1% rounding and one miscounted point, change nothing anyone would do.
- **Nothing** (counts). Both machines are correctly tied to their own scale loads, the yields recompute, and real low spots were kept and labeled. The two slips, a rounding difference and a count off by one, change nothing anyone would do.
- **Nothing**. Yields match the truck scale, both combines are properly corrected, real poor spots are kept, and all four files follow the company standard. The two small number slips change nothing anyone would do.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The 14NW map sheet says its average is 0.2% below the scale figure. Its own printed numbers, 231.7 against 232.0, give 0.1%. Either way it is far inside the 3% limit. *(fact or figure)*
2. The message says the position-based width correction on 14NW affects 69 points. The delivered point file has 70 such points. The yields themselves are calculated correctly. *(fact or figure)*

The verdict: Both maps and point files are sound and ready to use: each combine is correctly matched to its own scale loads, machine errors are removed, and the real low spots stay in. The only faults are two tiny number slips that change nothing.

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
| What it does best | Each combine is tied to its own scale loads, so both maps match the scale within a fraction of a percent while real low spots stay in. | Ties each combine to its own scale loads, including grain logged with the header up, so both maps land within 0.2% of the scale. | Each combine is calibrated to its own scale loads in each field, and both map averages land within about 0.1% of the scale. |
| What holds it back | The processing box is dense small print for a group viewing it on screen, and two minor counts or percentages are slightly off. | The 14NW processing box is dense, with a hard-to-follow partial-head note and a trivial rounding mismatch in the scale check. | The processing box on the 14NW map is dense, and one printed percentage and one point count are trivially off. |
| Why this grade | All four files follow the company standard and can be used as they are. My recalculation reproduced the calibration. Machine errors were removed, real crop damage was kept and labeled, and narrow passes were corrected more carefully than most technicians would. | All four files follow the company standard. Both machines are correctly calibrated, the voided ticket is excluded, machine errors are removed and real crop damage is kept and labeled. The only slips are trivial, so it can be forwarded as is. | All four files follow the company standard and the calibration checks out against the scale log. Machine errors were removed, real crop damage was kept and labelled, and partial passes were corrected. The only slips are harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Scale bushels from the ticket log (41889 void and 09SW left out): 14NW 15,119 + 12,976 = 28,095 bu at 27.6%; 22SE 8,204 + 6,938 = 15,141 bu at 16.8%. All match the maps.
- Calibration factors recomputed from raw flow and moisture: 0.9441 and 1.1203 on 14NW, 1.0189 and 1.0941 on 22SE. These match to within rounding (map shows 1.0186 for C1 on 22SE).
- Every kept point joined back to the raw export: positions, distance and moisture are unchanged, and calibrated yield reproduces to within about 0.1 bu/ac.
- Cleaning counts add up to 14,477 and 8,848 kept, matching the CSV row counts. Plugs, speed drops, GPS jumps, moisture dropouts and header-up points are gone, and no kept point falls outside the boundary.
- Partial swaths: C1 pass 30 at 300 in. and 22SE C2 pass 21 at 240 in. follow the field notes. The far west and far east widths agree with my own geometry, and 69 points were changed as the message says.
- Seams between C1 and C2 passes: neighbouring pass averages agree within a few bu/ac, so no visible step.
- Sand streak, thin outside round and wet hole are all kept in the points and on the maps.
- Independent 10 ft kriging gave averages of 231.65 and 204.46 bu/ac against 231.7 and 204.5 on the maps. Class acres agree within about 1 acre.
- Map sheets: legend hex colors, class breaks, acre and percent totals, scale bars, titles, legals, dates and net acres all check. One letter landscape page each, nothing overlapping or unreadable.
- CSV column order, 7-place coordinates, 1-decimal yield and all four file names follow YM-03.

Inspector 2:

- Scale bushels recomputed from tickets (void 41889 and 09SW left out): 14NW C1 15,119, C2 12,976, total 28,095; 22SE C1 8,204, C2 6,938, total 15,141. All match.
- Delivered moisture, weighted by net weight: 27.6% and 16.8%. Matches.
- Monitor bushels and factors recomputed from raw flow x time: 0.9441, 1.1203, 1.0186, 1.0941. All match to within a bushel or two.
- Clean CSVs joined back to the raw files: every row matches, and position, distance and moisture are unchanged. Yld\_Dry\_Cal equals the swath-corrected raw yield times the factor. Column order and file names follow YM-03.
- Point counts: 14,477 and 8,848 kept, and the removal lines add up on both sheets. Plugs, GPS jumps, 0/45% moisture readings, speed drops and pass ramps are out. No kept point is outside the boundary.
- Real low areas: the sand streak, thin outside round and wet hole are still in the points and on the maps.
- Partial heads: C1 pass 30 at 300 in. and C2 pass 21 at 240 in. agree with the notes and with pass spacing. Corrected far west and far east yields fall in line with neighboring passes.
- Surface re-gridded independently: averages of about 231.7 and 204.5, with class acres close to the printed legends. Legend acres and percents add to 121.1, 74.0 and 100.
- Map sheets: legend hex colors, scale bar length, boundary shape, title block, harvest dates, legal descriptions and net acres are all correct. No overlapping or unreadable text.
- Seams between machines: calibrated pass medians on each side of every C1/C2 land boundary agree within about 2%.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Scale dry bushels (56 lb at 15.5%, water correction only, VOID ticket 41889 and field 09SW left out): 14NW 28,095 bu (C1 15,119 from 987,960 wet lb; C2 12,976 from 848,580 wet lb). 22SE 15,141 bu (C1 8,204 from 466,720 lb; C2 6,938 from 394,900 lb).
   - The work **agrees**
2. Scale average yield: 14NW 28,095 / 121.1 ac = 232.0 bu/ac; 22SE 15,141 / 74.0 ac = 204.6 bu/ac. Cleaned map averages should fall within 3%: about 225-239 and 198.5-210.7. Reference cleaning gave 231-236 and 203-208.
   - The work **agrees**
3. 14NW calibration factors (scale dry bu / monitor dry bu over all logged grain): C1 about 0.944 (monitor read high), C2 about 1.120 (monitor read low). Head-down points only gives 0.947 and 1.124. On wet weight alone, before moisture correction, 0.958 and 1.130.
   - The work **agrees**
4. 22SE calibration factors, same method: C1 about 1.019, C2 about 1.094. Head-down only gives 1.023 and 1.097. Wet weight alone 1.014 and 1.098. The alternating C1/C2 land stripes visible in the raw data should largely disappear after calibration.
   - The work **agrees**
5. Average delivered moisture, weighted by load: 14NW about 27.6%, 22SE about 16.8%.
   - The work **agrees**
6. Points logged: 14NW 15,672 (425 head-up), 22SE 9,527 (245 head-up). Reasonable cleaning (head-up, pass starts and ends, speed extremes at plugs, GPS strays outside the boundary, bad moisture readings, overlap into end rows) keeps roughly 14,000-14,700 and 8,500-9,000.
   - The work **agrees**
7. Partial swaths logged at 360 in. are corrected or dropped: 22SE C2 pass 21 on the east edge (8 rows, 240 in., raw yield reads about one third low); 14NW C1 pass 30 north of the pivot point (10 rows, 300 in.); 14NW C1 pass 3 and C2 pass 41 on the far west and far east edges.
   - The work **agrees**
8. Real low areas stay on the maps: the NW-SE sand streak and thin outside round in 14NW, and the drowned wet hole near the southeast end of 22SE (about 2 ac under 100 bu/ac, about 3.5 ac under 140).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
