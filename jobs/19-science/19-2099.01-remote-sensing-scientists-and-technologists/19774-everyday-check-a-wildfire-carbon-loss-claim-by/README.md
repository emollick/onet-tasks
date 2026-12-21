# Check a wildfire carbon loss claim by satellite

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Scientists and Technologists](../README.md) › everyday assignment for O\*NET task 19774

> **O\*NET task:** Use remote sensing data for forest or carbon tracking activities to assess the impact of environmental change.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Estimate live tree carbon lost in a New Mexico forest fire from Landsat images and field plots, map the severity, and test the landowner's claimed loss. |
|:---|:---|
| Employer (invented) | Caprock Greenhouse Gas Verification, LLC, Amarillo, TX |
| To hand over | Excel workbook and one-page burn severity map (PDF) |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 13) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#job-26-031-tres-hermanas** · Tuesday, April 14, 2026
>
> **Maxine Berry** 10:52 AM  
> Rachel, need you on Tres Hermanas. Dennis Padilla's reversal estimate for the Cerro Hondo Fire came in and it's all off a helicopter sketch they did three months after the fire. I don't want to go on site with that as the only number
>
> **Maxine Berry** 10:53 AM  
> Can you do the satellite check per WI-12? Our own live tree carbon loss by stand, then against his claim
>
> **Maxine Berry** 10:54 AM  
> What I need back:
> 1. the workbook (xlsx)
> 2. the severity map, one page PDF. It goes in the file and I'm taking a print to the site visit
>
> **Emily George** 10:58 AM  
> Everything's in the job folder:
> - Landsat clips, 20 June 2024 and 23 June 2025 (two zips)
> - stand lines and final fire perimeter (geojson, UTM 13N)
> - their stand inventory
> - their estimate, dated 6 March
> - our check cruise plots
> - WI-12, current rev
>
> **Daniel Hudson** 11:03 AM  
> Those are my crew's plots from last September. Two didn't get remeasured, they're marked. Plot centers are good to 5 m or better
>
> **Maxine Berry** 11:07 AM  
> Sorry, between calls. On the summary sheet: is his total materially off or not, which way, and which stands do I ask him about. Write the finding so I can paste it into the findings log, 3 or 4 sentences, plain enough that Dennis can read it
>
> **Maxine Berry** 11:08 AM  
> Karen reviews it Friday morning so Thursday end of day please. Site visit is May 5
>
> **Maxine Berry** 11:08 AM  
> ok next call, thx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CerroHondo\_perimeter.geojson](inputs/CerroHondo_perimeter.geojson) · map data, 4 KB
- [Landsat8\_20240620\_clip.zip](inputs/Landsat8_20240620_clip.zip) · ZIP archive, 676 KB
- [Landsat8\_20250623\_clip.zip](inputs/Landsat8_20250623_clip.zip) · ZIP archive, 691 KB
- [TresHermanas\_reversal\_estimate\_2026-03-06.pdf](inputs/TresHermanas_reversal_estimate_2026-03-06.pdf) · PDF, 6 KB
- [TresHermanas\_stand\_inventory\_2024.xlsx](inputs/TresHermanas_stand_inventory_2024.xlsx) · Excel workbook, 8 KB
- [TresHermanas\_stands.geojson](inputs/TresHermanas_stands.geojson) · map data, 19 KB
- [WI-12\_satellite\_check\_of\_fire\_reversals.docx](inputs/WI-12_satellite_check_of_fire_reversals.docx) · Word document, 39 KB
- [check\_cruise\_plots\_Sept2025.csv](inputs/check_cruise_plots_Sept2025.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TresHermanas\_CerroHondo\_satellite\_check.xlsx](output/TresHermanas_CerroHondo_satellite_check.xlsx) · Excel workbook, 1.3 MB
- [TresHermanas\_CerroHondo\_severity\_map.pdf](output/TresHermanas_CerroHondo_severity_map.pdf) · PDF, 93 KB

TresHermanas\_CerroHondo\_severity\_map.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TresHermanas_CerroHondo_severity_map.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Maxine, the workbook and the one-page severity map are done. **Dennis's total is materially off, on the low side.**
>
> | Live tree carbon loss | tCO2e |
> |---|---|
> | Claimed, 6 March | 106,230 |
> | Ours | 119,753 (90% interval 111,694 to 127,812) |
> | Difference | −13,523, or −11.3% of ours (limit is 5%) |
>
> **Stands to ask him about**
> - **He is lower than us:** TH-20 (−4,682), TH-14 (−4,462), TH-16 (−3,918) and TH-15 (−1,397). These four account for the whole shortfall.
> - **He is higher than us:** TH-08 (+1,510). Cloud hid a quarter of that stand in the 2025 image. If the hidden part lost about 56% of its carbon, his figure is right, so ask rather than assert.
> - **The other 18 burned stands:** together they agree with ours within 1%.
>
> His arithmetic, acres inside the perimeter and inventory figures all check out. The gap is in how severity was called. The likely reason is timing: he sketched in October 2024, and our image and plots would catch trees that died after that. The data fit that but don't prove it.
>
> The finding is on the Summary sheet, four sentences ready to paste, with a question for each stand below it.
>
> **For Karen on Friday**
> - **Bottom of our interval:** his claim is only 4.9% below the low end, just inside the 5% limit. WI-12 tests against the central figure, so the finding stands.
> - **Cloud:** it hid 257 of the 5,351 project acres inside the perimeter. Even if those acres lost nothing, he would still be 7.7% low.
> - **TH-21:** I left it out of the seasonal correction because it was thinned between the two images.
> - **Plots:** two of Daniel's plots fell under cloud or shadow and are not used, on top of the two not remeasured. That leaves at least eight in every burned class, against a minimum of five.
>
> **Before May 5:** we have no plots in TH-15 or TH-16, and only one usable plot in TH-20, on lightly burned ground. If Daniel can get a few plots into those stands and the cloud-covered part of TH-08, you'd have ground evidence where the disagreement is.
>
> Print the map at 100% on letter paper to keep the 1:42,000 scale.
>
> Files are in output/:
> - TresHermanas_CerroHondo_satellite_check.xlsx
> - TresHermanas_CerroHondo_severity_map.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reran the calculation from the raw images, and every stand loss, the total and the error range matched. The summary answers all Maxine's questions, the finding is ready to paste, and the map has everything required.
- **Nothing** (counts). Recalculating from the raw satellite images gave the same total, range and stand figures. The answer is clear, the finding can be pasted as written, the limits are stated honestly, and the one-page map is ready to print.
- **Nothing**. I reran the calculation from the raw images and plots and got the same figures for every stand. The summary answers all her questions, the finding is ready to paste, and the one-page map prints cleanly.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The work shows the claim is 11.3% too low, names the five stands to ask about, and supplies a clear finding and a complete map. Recalculating from the satellite images and plots gave the same figures, and no real mistakes were found.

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
| What it does best | It follows the work instruction exactly, skipping the thinned stand and cloud-hidden plots, and gives a traceable answer with stand-specific questions for Dennis. | It follows the written method exactly, avoids the harvested-stand and cloud traps, and turns the result into a clear verdict with stand-by-stand questions. | It follows the work instruction exactly, skips the thinned stand and clouded plots, and turns the result into specific questions for each stand. |
| What holds it back | The summary sheet is dense and prints small, and the paste-in finding packs many numbers into long sentences for a lay reader. | The paste-in finding packs many numbers into long sentences, and the summary notes are dense for a manager reading quickly. | The summary sheet is dense with small text, and the paste-in finding uses long, number-heavy sentences for a lay reader. |
| Why this grade | It answers plainly that the claim is 11.3% low, names five stands to query, and is honest about cloud and thin plot evidence. The map is ready to print, and testing found no mistake that matters. | The numbers hold up and trace back through live formulas to the satellite data. The verdict is immediate, the five stands come with useful questions, limits are stated honestly, and the map is ready to print. | The answer is clear and correct: the claim is 11.3% low, with five stands to query. The calculations are live and traceable, the limits are stated honestly, and the map is ready to print for the site visit. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the carbon loss from the original satellite images and got the same total, range and five stands. The finding is ready to paste and the map is complete. The one-acre mismatch in a note changes nothing.
- **Nothing** (counts). I reran the calculation from the raw images and plots, and every stand loss, the total and the range matched. The finding and map are ready to use. The 5,350 versus 5,351 acre mismatch changes nothing.
- **Nothing**. I reran the images, plots and stand figures independently and got the same totals, interval and queried stands. The finding is ready to paste and the map prints properly. The one-acre mismatch in a note changes nothing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Summary sheet's cloud note says 257 of 5,350 acres, but the work's own Stands sheet, map and message all give 5,351 project acres inside the fire perimeter. 5,350 is the operator's figure. *(wording)*

The verdict: The carbon loss, uncertainty range, stands to question and map acreages all hold up when recalculated from the satellite images and plots. The finding is clear and ready to paste, with its limits stated openly. Only a trivial one-acre inconsistency was found.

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
| What it does best | The carbon loss figures hold up when rebuilt from the raw images, and they lead to a clear verdict with a specific question for each disputed stand. | It gives a clear, traceable verdict on the claim, with a specific question for each disputed stand and honest limits on the evidence. | Gives a traceable answer on the claim, names five stands to query with specific questions, and says plainly where its own evidence is thin. |
| What holds it back | The paste-ready finding packs many figures and stand numbers into long sentences, and one cloud note says 5,350 acres where the rest says 5,351. | The Summary sheet is dense with small notes, and its cloud note uses the operator's 5,350 acres instead of its own 5,351. | The Summary sheet is dense with small notes, and it quotes 5,350 project acres where the rest of the work says 5,351. |
| Why this grade | My own rerun from the satellite files gave almost the same total and the same five stands. It avoids the thinned-stand and cloud traps, admits where evidence is thin, and the map is ready to print. | The numbers follow the required method and can be traced back to individual pixels. The finding is ready to paste, the map is ready to print, and the warnings about cloud and thin plot evidence exceed usual practice. | It follows the required method correctly, avoids traps such as the thinned stand and cloud-covered plots, and gives a paste-ready finding and print-ready map. The only confirmed slip is a one-acre mismatch that changes nothing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt dNBR from the Landsat B5/B7 digital numbers with the MTL scaling, masking QA\_PIXEL bits 0 to 4 on both dates: all 42,603 pixel rows match on dNBR, stand, perimeter and left-out flag
- Recomputed the offset: 30.768 from 14,186 clear pixels more than 90 m outside the perimeter, TH-21 skipped (34.4 if it is left in). Matches
- Assigned all 45 plots to pixels and classes: P10 and P33 masked, P14 and P31 not remeasured. Counts 9/11/10/8 and factors 0.095/0.225/0.663/0.941 match
- Recomputed loss by stand and the project total: 119,753 tCO2e, every stand matches
- Recomputed the 90% interval: 111,694 to 127,812. Matches
- Checked the claim table against the operator PDF: stand acres, classes and losses are transcribed correctly and re-add to 106,230
- Applied the WI-12 query test (over 1,000 tCO2e and over 10%): TH-08, TH-14, TH-15, TH-16 and TH-20 only. Project difference is -11.3%, material
- Checked the side claims: 56% break-even for the hidden part of TH-08, 7.7% low if cloud acres lost nothing, 4.9% at the low end of the interval, other 18 stands within 1%. All correct
- Recalculated the workbook in LibreOffice: no cached value changed and there are no formula errors
- Compared the map with my own class raster, perimeter and stands: pattern, cloud areas, labels, queried stands, class acres, scale bars and 1:42,000 scale are right, and all WI-12 map items are present
- Checked against the request: workbook, one-page landscape letter PDF, four-sentence finding, direction and stands to ask about are all there

Inspector 2:

- Rebuilt the whole WI-12 calculation from the Landsat bands, QA\_PIXEL, stand lines, perimeter, inventory and plots. Got 119,753 tCO2e with a 90% interval of 111,694 to 127,812, the same as submitted.
- Offset: median dNBR of clear pixels more than 90 m outside the perimeter, without TH-21, is 30.77 from 14,186 pixels. With TH-21 it is 34.4. Both match.
- Compared all 42,603 rows of the Pixels sheet with my own stand, perimeter, QA and dNBR values: no mismatches.
- Plot classes and loss factors (0.095, 0.225, 0.663, 0.941; n = 9, 11, 10, 8) and their standard errors match. P10 and P33 are on left-out pixels; P14 and P31 were not remeasured.
- All stand losses, acres inside the perimeter, left-out acres (257) and class acres match my figures.
- Query test: only TH-08, 14, 15, 16 and 20 meet both limits. Project difference is -13,523, or -11.3%, so it is material.
- Checked every inventory, claim and plot input in the workbook against the source files: no transcription errors. The operator's table re-adds as stated.
- Side claims hold: 56% break-even for the hidden part of TH-08, 7.7% low if the hidden acres lost nothing, 4.9% below the bottom of the interval, and the other 18 stands within 1%.
- Image record: scene IDs, dates, TH-21 median of 207.8, 39 pond pixels, 5 pixels in two stands, and the 5 m sensitivity of P03 and P30 all confirmed.
- Recalculated the workbook in LibreOffice: the headline, interval and 'Typed figures still match?' check all hold.
- Map: one landscape letter page. Classes, cloud areas, perimeter and stand labels match my own plot. Scale measures about 1:42,000, the scale bars are right, and every element WI-12 asks for is there.
- Finding is four plain sentences and covers whether the claim is material, which way, and which stands to ask about. All requested deliverables are present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. dNBR offset = 30.8 (about 31): median dNBR of clear stand pixels more than 90 m outside the perimeter, with TH-21 left out because it was thinned Oct 2024 to Jan 2025; NBR from bands 5 and 7 scaled to reflectance (x 0.0000275 - 0.2).
   - The work **agrees**
2. Loss factors from 41 usable plots (P14 and P31 not remeasured, P10 and P33 under cloud or shadow; 3 of the 41 fall in unburned): low 9.5% (n=9), moderate-low 22.5% (n=11), moderate-high 66.3% (n=10), high 94.1% (n=8); unburned set to zero.
   - The work **agrees**
3. Independent project loss = 119,753 tCO2e, 18.9% of the 632,511 tCO2e pre-fire live stock: stand acres x live tCO2e/ac x share in perimeter x class mix x class factor, summed over stands.
   - The work **agrees**
4. 90% interval = +/- 8,059 tCO2e (111,694 to 127,812), from class factor standard errors 0.028, 0.021, 0.042, 0.021 carried through the carbon exposed in each class.
   - The work **agrees**
5. Claimed loss 106,230 tCO2e is 13,523 tCO2e below ours (-11.3%); over the 5% limit, so a material understatement, and it falls below the 90% interval.
   - The work **agrees**
6. Stands to query (over 1,000 tCO2e and over 10%): TH-14 ours 11,972 vs claimed 7,510 (-37%); TH-15 ours 2,808 vs claimed 1,411 (-50%); TH-16 ours 8,885 vs claimed 4,967 (-44%); TH-20 ours 12,321 vs claimed 7,639 (-38%); TH-08 ours 6,552 vs claimed 8,062 (+23%). The first four are under-claimed, TH-08 is over-claimed.
   - The work **agrees**
7. Acres by class inside the perimeter (project stands, 5,351 ac): unburned 1,081, low 1,489, moderate-low 1,248, moderate-high 1,093, high 440, after about 257 ac of cloud and shadow (TH-07, TH-08, TH-16, TH-17 mainly) are given their stand's class mix.
   - The work **differs, and the work is right**: Map lists clear acres with 257 hidden acres shown separately; Claim sheet's spread totals match these figures.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
