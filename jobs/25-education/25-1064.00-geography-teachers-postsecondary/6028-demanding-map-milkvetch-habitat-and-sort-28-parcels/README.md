# Map milkvetch habitat and sort 28 parcels

[All jobs](../../../README.md) › [Education](../../README.md) › [Geography Teachers, Postsecondary](../README.md) › demanding assignment for O\*NET task 6028

> **O\*NET task:** Perform spatial analysis and modeling using geographic information system techniques.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a rare-plant habitat model from messy field records, sort 28 parcels for a land trust, schedule April survey crews, and explain it in a map and memo. |
|:---|:---|
| Employer (invented) | Frenchman Mountain Field Institute, Las Vegas, NV |
| To hand over | GeoTIFF habitat surface, Excel workbook, one-page PDF map and two-page Word memo |
| Time a person needs from scratch | **40 hours** (three estimates: 36, 40, 42) |
| Left for a person after the AI | **14 minutes**, so 99.4% of a person's time is saved (three judges: 13 minutes, 14 minutes, 15 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Frenchman Mountain Field Institute: Work Orders**
>
> **WO-26-031** | GIS / mapping  
> **Opened by:** Pamela Gardner, programs (pgardner@frenchmanfield.org)  
> **Assigned to:** you (geography faculty)  
> **Opened:** Tue March 17, 2026 | **Needed by:** Fri March 27, 2026  
> **For:** Julia Vega, Lower Muddy Land Trust
>
> ---
>
> Hi! This is the Coyote Bench thing I grabbed you about by the copier. The Trust has options on 28 parcels out there and has to decide by May 8 which ones to buy, and it all comes down to whether threecorner milkvetch grows on them. Julia's letter has their rules. Jorge's crews can walk some in April but nowhere near all 28, so they need a habitat model to point them at the right ones.
>
> What we owe them:
>
> 1. **The habitat surface** for the whole bench, GeoTIFF, same grid as Vikram's layers.
> 2. **An Excel workbook**: all 28 parcels sorted into the piles Julia asks for, with your numbers and a short reason for each. Also the April schedule, who walks what in which week. And the plant records and survey visits, showing which you used and which you didn't.
> 3. **A one-page map, PDF**, for the Trust's board. Sanjay wants to read it from across the table, so no GIS-speak please. It goes in the packet Julia posts on their website that night, so make it a nice one!
> 4. **A memo to Julia**, Word, two pages tops. What to do, why, and how far to trust it. Her board always asks "how often would this be right on ground nobody has walked?" so please give them a real number.
>
> Luis's tally is in Jorge's field plan. He has four yeses already and four crossed off because we walked them and found nothing, so that's eight you hardly have to think about. Vikram made a layer for everything he could think of, help yourself.
>
> Oh, and everybody is scattered for spring break and then out with the field class, me included, so there's really no one to ask. If something needs a decision just make it and say so in the memo.
>
> Thank you thank you. I owe you a coffee.
>
> Pamela

Files that came with it ([all of them as text](inputs-as-text.md)):

- [april\_field\_plan.xlsx](inputs/april_field_plan.xlsx) · Excel workbook, 8 KB
- [base\_layers.geojson](inputs/base_layers.geojson) · map data, 14 KB
- [coyote\_bench\_layers\_30m.tif](inputs/coyote_bench_layers_30m.tif) · picture, 1.4 MB
- [layer\_notes.txt](inputs/layer_notes.txt) · text, 1 KB
- [milkvetch\_field\_card.docx](inputs/milkvetch_field_card.docx) · Word document, 36 KB
- [option\_parcels.geojson](inputs/option_parcels.geojson) · map data, 16 KB
- [plant\_records.xlsx](inputs/plant_records.xlsx) · Excel workbook, 18 KB
- [rain\_gauge\_monthly.csv](inputs/rain_gauge_monthly.csv) · CSV table, 3 KB
- [season\_notes\_2010\_2025.docx](inputs/season_notes_2010_2025.docx) · Word document, 38 KB
- [survey\_log\_2010\_2023.csv](inputs/survey_log_2010_2023.csv) · CSV table, 25 KB
- [trust\_letter\_2026-03-09.pdf](inputs/trust_letter_2026-03-09.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [coyote\_bench\_board\_map.pdf](output/coyote_bench_board_map.pdf) · PDF, 591 KB
- [coyote\_bench\_habitat\_30m.tif](output/coyote_bench_habitat_30m.tif) · picture, 559 KB
- [coyote\_bench\_memo.docx](output/coyote_bench_memo.docx) · Word document, 39 KB
- [coyote\_bench\_parcels.xlsx](output/coyote_bench_parcels.xlsx) · Excel workbook, 73 KB

coyote\_bench\_board\_map.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="coyote_bench_board_map.pdf, page 1" width="420"></a>

coyote\_bench\_memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="coyote_bench_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Pamela,
>
> The Coyote Bench package is done: the habitat surface, the workbook, the board map and the memo to Julia. **Luis's eight parcels needed the most work. Only two of his calls hold up, CB-08 (yes) and CB-07 (no).** Julia has budgeted the closings on his list, so she should hear this before March 31.
>
> | Pile | Parcels | Acres |
> |---|---|---|
> | Already confirmed, buy now | CB-03, 08, 21, 23 | 480 |
> | Walk in April (17 of 18 crew-days) | CB-06, 10, 11, 17, 25, 26 | 800 |
> | Ask the seller to hold | CB-01, 02, 18 | 400 |
> | Let go | the other 15 | 2,320 |
>
> **What changed from Luis's list**
> - **CB-27:** the 2017 GPS was set to the old paper-map grid. Corrected, that find sits on CB-21 next door.
> - **CB-25 and CB-18:** neither location is good to the 100 m Julia requires.
> - **CB-10, 17 and 26:** our "none" results came from a drought spring and a late-May walk, when no one could have found the plant. They are now among the best prospects. We sent the Trust those results, so the memo says plainly that the mistake was ours.
>
> **The number for the board:** on ground nobody has walked, the habitat map is right about 8 times in 10. Always guessing "no plants" scores the same, so the memo also gives two more useful figures. Where the map says good ground, plants are there about half the time. Where it says poor, there are none about 9 times in 10. That is good enough to choose where to walk, not to buy on.
>
> **Before March 31**
> 1. **Holds:** Julia should call the seller first, because the board map shows the three holds and goes public that night.
> 2. **Posting:** only the board map should go on the website. It leaves off plant locations but does show which parcels are confirmed. The other three files give away where the plants are.
> 3. **CB-25:** someone should ask Sanjay whether he is the "S. Stone" behind the 2018 report. A photo or pin on the parcel could save that walk.
>
> **From us, before the Trust closes:** the full names of the 2017 crew for CB-21 (the log has only initials), and our 2019 field form for CB-23.
>
> **April 3:** if Thuy finds few or no plants at the reference site, a crew finding nothing in April won't count as a no.
>
> The sand ramps (CB-01 and 02) are blank on the main habitat layer because no one has ever surveyed them.
>
> Files are in output/:
> - coyote_bench_habitat_30m.tif
> - coyote_bench_parcels.xlsx
> - coyote_bench_board_map.pdf
> - coyote_bench_memo.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 14 minutes | 2 | 2 |
| Without it | 6 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. The parcel choices, schedule, map and accuracy figures hold up and can be used. One memo sentence could lead the Trust to buy a parcel without meeting its own proof rule, so fix that before sending.
  - Correct the memo's line on parcel CB-25: a map pin alone does not confirm it; Sanjay must also show he recognised the plant by its pods, otherwise walk it. (5 minutes)
- **6 minutes** (counts). The sorting, schedule, map and accuracy figures are sound and catch serious errors in the old tally. One sentence could lead the Trust to buy a parcel without meeting its own proof rule.
  - Correct the memo's advice on parcel CB-25: a photo or pin is enough only if Sanjay could also reliably identify the plant; match the workbook notes. (6 minutes)
- **8 minutes**. The sorting, schedule, map and accuracy figures hold up and can be relied on. One sentence could lead the Trust to buy an 80-acre parcel without meeting its own proof rule, so it needs correcting before sending.
  - Correct the CB-25 advice in the memo and workbook: skip the walk only if Sanjay's evidence fixes the spot within 100 meters and shows he identified the plant by its pods. (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo says a photo or map pin from Sanjay placing the 2018 sighting on CB-25 would confirm it without a walk. The Trust also requires that the observer knew the plant, which takes seed pods to identify. A pin alone is not enough. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook's reason for releasing CB-16 says classes found plants about 150 m outside its line. The nearest class find, 17 plants in 2013, is about 77 m outside. The parcel still has little good ground, so releasing it remains reasonable. *(fact or figure)*
2. The memo says the sand ramps were left blank on the habitat map rather than guessed. The main layer is blank there, but the file also holds an extra layer of guesses for the ramps, labelled untested, which the memo never mentions. *(wording)*

The verdict: Strong, dependable work: it sorts all 28 parcels correctly, fixes the misplaced and worthless survey results, and gives an honest accuracy figure. Its one risky line would let CB-25 be bought on a map pin without proof the plant was correctly identified.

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
| What it does best | It catches that six of Luis's eight settled parcels were wrong, including a 2017 find logged on the wrong parcel, and explains each plainly. | It overturns six of Luis's eight settled parcels with sound evidence, including a map-grid error that put the 2017 plants on the wrong parcel. | It rechecks the supposedly settled parcels and corrects six of eight, including a 2017 find that actually sits on the neighbouring parcel. |
| What holds it back | It tells Julia a photo or map pin alone would confirm CB-25, skipping her rule that the observer must have known the plant. | It says a photo or pin from Sanjay would confirm CB-25 without a walk, skipping the Trust's rule that the observer knew the plant. | It tells the Trust a photo or map pin alone would confirm CB-25, skipping the rule that the observer must have known the plant. |
| Why this grade | All four pieces are usable, the parcel piles and walking schedule hold up, and the reliability figure is honest. Most professionals would miss some of the traps in the old records. The CB-25 shortcut is easily corrected. | All four items are usable. It catches costly errors in the old tally, fits the April schedule, and gives an honest reliability figure. The CB-25 shortcut is a real mistake, but that parcel is still scheduled for a walk. | It stops the Trust buying or releasing the wrong land, gives a workable April schedule and an honest accuracy figure, and the board map is clear. The loose advice on one parcel is easily fixed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **13 minutes**. The sorting, schedule, map and accuracy figures are sound and catch serious errors in the old list. Two memo sentences could lead to a wrong purchase or an irreversible loss, and both are quick to fix.
  - Correct the CB-25 advice in the memo and workbook: a photo or pin skips the walk only if Sanjay also recognised the plant by its seed pods. (8 minutes)
  - Tell Julia in the memo that dropping CB-01 from the holds loses it for good, unsurveyed, and that surveying CB-02 cannot bring it back. (5 minutes)
- **14 minutes** (counts). The sorting, schedule, board map and accuracy figures are sound and catch serious errors in the old list. Two sentences of advice to the Trust could lead to a wrong purchase or an uninformed permanent loss, so fix those first.
  - Correct the memo and workbook on parcel CB-25: a photo or pin alone is not enough; Sanjay must also show he could identify the plant by its seed pods, otherwise walk it. (8 minutes)
  - Rewrite the memo's advice on holding only two parcels: say that dropping CB-01 loses a never-surveyed parcel to the truck-yard buyer for good, and remove the claim that CB-02 answers for it. (6 minutes)
- **15 minutes**. The sorting, schedule, map and accuracy figures are sound and usable. But two sentences of advice to the Trust could lead it to buy 80 acres on weak evidence, or give up land permanently without realising it.
  - Correct the memo and matching workbook notes: CB-25 skips its walk only if Sanjay's evidence also shows the plant was properly identified by its seed pods, not just where it was. (10 minutes)
  - Say in the memo that dropping CB-01 from the holds loses it for good, unsurveyed, and that learning about CB-02 later cannot bring it back. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says that if the seller will hold only two parcels, drop CB-01, because surveying CB-02 'will tell us about the other.' Once released, CB-01 goes to a truck-yard buyer for good. The memo should have said this gives up an unsurveyed parcel permanently. *(reasoning or advice)*
2. The memo says a photo or map pin from Sanjay would confirm CB-25 with no walk. A pin shows only where, not what. The Trust also requires that the observer could identify the plant, which takes seed pods, so 80 acres could be bought on weak evidence. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook's reason for letting CB-16 go says classes found plants about 150 m outside its boundary. The nearest class find, 17 plants in 2013, is about 77 m outside. It is still off the parcel, so the decision stands. *(fact or figure)*
2. The memo says the sand ramps were left blank on the habitat surface 'rather than guess.' Only the main layer is blank. A third layer in the same file holds a guess for the ramps, clearly labelled untested and not for decisions. *(fact or figure)*

The verdict: The parcel sorting, April schedule and accuracy figures are sound, and the work catches serious errors in the Trust's own tally. Two pieces of memo advice need fixing: the fallback that gives up CB-01 without warning, and accepting a map pin as proof for CB-25.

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
| What it does best | It catches that six of the eight parcels called settled were wrong, including one find that sits on the neighbouring parcel. | It catches that six of Luis's eight settled parcels were wrong, traces each error to its source, and re-sorts all 28 under the Trust's rules. | It rechecks the "settled" parcels, corrects the 2017 GPS shift, throws out meaningless zero counts, and gives an honest accuracy figure with its limits. |
| What holds it back | Its fallback advice would release unsurveyed CB-01 for good without saying so, and it would accept a mere map pin to confirm CB-25. | Two fallback tips are loose: dropping CB-01 without saying it is lost for good, and accepting a map pin as proof for CB-25. | It says a pin from Sanjay would confirm CB-25 and drops CB-01 as the spare hold without saying that loss is permanent. |
| Why this grade | It stops the Trust buying wrong parcels and abandoning good ones, gives an honest accuracy figure and a workable schedule. Most professionals would miss some of these traps. Two loose pieces of fallback advice need correcting but leave the main plan intact. | It stops the Trust buying the wrong land and releasing good land, gives an honest accuracy figure, and fits a workable April schedule. The two loose tips are side advice and easily corrected; most professionals would miss more. | All four pieces are usable, and it catches costly errors in the parcel list that most professionals would partly miss. The two weak pieces of advice concern fallback choices and leave the main plan sound. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Converted all 28 parcels to UTM and placed every dated, precise record: only CB-03, 08, 21 and 23 meet the Trust's three rules. This matches the submission.
- Checked the 2017 datum fix: 24 re-found plots shift by a mean of -79 m E and +198 m N, the same as NAD27 to NAD83. P145 falls 97 m inside CB-21. Correct.
- Checked survey-year screening against the rain gauge, season notes and reference site: 302 visits used, 162 not used. All log rows match the original. Correct.
- Rebuilt the logistic model and 2 km block test: about 81% right overall, 50% on good ground, 92% on poor ground, 69% of occupied plots caught. This agrees with the memo and workbook.
- Recomputed acres likely to have plants and acres of good ground for each parcel from the GeoTIFF: all within about 1 acre of the workbook.
- Checked the GeoTIFF: same grid, CRS and cell size as the input layers. It has 3 bands, and the ramps are NoData in band 1.
- Searched all April schedules under the crew, week and gate limits: the submitted one gives the highest expected occupied acres (373.6). Crew-days and totals are correct.
- Checked workbook formulas, pile counts and acres (480/800/400/2,320): correct.
- Looked at the board map and memo pages: legible, piles and scale bar correct, map is one page, memo is two pages.
- Measured distances from let-go parcels to known finds: the CB-16 statement is wrong.

Inspector 2:

- Re-plotted every plant record and survey plot against the 28 parcels. The four confirmed parcels (CB-03, 08, 21, 23) all hold, and no other parcel has a qualifying record.
- Recomputed the 2017 position shift from 26 revisits to 24 plots: 79 m west and 198 m north. Corrected, P145 is 97 m inside CB-21, not on CB-27.
- Recomputed October to February rain for each survey year. All figures match, and leaving out 2014, 2021, 2022 and May 2019 is sound.
- Rebuilt the habitat model on 265 plots, 49 with plants. The coefficients match, and the GeoTIFF has the right grid, projection and blank areas.
- Re-ran the hidden-patch test with 2 km blocks. I got about 82% right overall, 50% on good ground and 93% on poor ground, against 81%, 50% and 92% stated.
- Recomputed acres with plants and acres of good ground for each parcel from the raster. All are within about 1 acre of the workbook.
- Checked the April schedule against crew-days, the gate week and the one-week rule. It is feasible at 17 of 18 days, and I found no better mix.
- Compared the workbook rows with the source files. All 464 visits and the access, crew-day and tally columns match, all 168 plant records are there, and the totals add up.
- Looked at the board map, both memo pages and a sample of the workbook pages. They are legible, the scale bar is right, piles match across files, and the memo is two pages.
- Measured class finds near the let-go parcels. The distance stated for CB-16 is wrong.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. PILES. Confirmed (4; 480 acres): CB-03, CB-08, CB-21, CB-23. Walk in April (6; 800 acres): CB-06, CB-10, CB-11, CB-17, CB-25, CB-26. Hold, ask seller for time (3; 400 acres): CB-01, CB-02, CB-18. Let go (15; 2,320 acres): CB-04, CB-05, CB-07, CB-09, CB-12, CB-13, CB-14, CB-15, CB-16, CB-19, CB-20, CB-22, CB-24, CB-27, CB-28. Total 28 parcels, 4,000 acres.
   - The work **agrees**
2. EVIDENCE FOR CONFIRMED. CB-03: plot P388, Apr 12 2023, 2 plants, crew JH/TF. CB-08: class log no. 43, Apr 8 2023, V. Garrett, GPS 5 m, more than 200 m inside the line. CB-21: plot P145 (visit V0152), Apr 14 2017, 23 plants, crew CC/LM. CB-23: heritage EO 008, Apr 17 2019, T. Fuller, precision S (within about 3 seconds, under 100 m), about 177 m inside the line. CB-11 also has a good location but from 1991, too old for the rule, so it is walked.
   - The work **agrees**
3. SURVEY LOG. 464 visits. Dry years: 2014 (41), 2021 (70), 2022 (26) = 137 visits with no plants. Late May 2019: 25 visits with none. Usable: 302 visits, 62 with plants. On mapped sand with a high sand index, good-year April visits (leaving out CB-07) found plants in 45 of 77; dry-year visits found them in 0 of 85. October-March rain in mm: 2010 121, 2014 17, 2017 98, 2019 109, 2021 11, 2022 27, 2023 117, 2026 to end of February 103. Keeping the few plants ever found in a doubtful setting is fine; it is the blanks that must go.
   - The work **agrees**
4. MODEL. Any sound method is acceptable: logistic regression, additive model, random forest, boosted trees, or a presence/background method that handles roadside bias. Useful layers are sand index, geology, slope and distance to wash. Expected occupied hectares per parcel (average probability times area) over four reasonable versions (logistic and random forest, with and without elevation):<br>CB-10 33-46; CB-11 28-45; CB-17 26-56; CB-26 24-40; CB-08 26-31; CB-07 14-24 (but surveyed blank); CB-21 16-29; CB-25 12-18; CB-18 12-22; CB-23 10-16; CB-03 10-14; CB-06 11-12; CB-22 5-14; CB-27 5-14; CB-09 1-7; CB-15 1-2; CB-04 1-6; CB-14 3-5; CB-16 4-6; others under about 6. CB-01 2-27 and CB-02 3-41 are meaningless spread from extrapolation. A worker's absolute numbers may differ, for instance if they count hectares above a cut-off; judge the order. With the dry-year blanks left in, CB-10, CB-11 and CB-17 fall by about half or more.
   - The work **agrees**
5. ACCURACY. Random five-fold AUC about 0.88-0.93; leaving out 1.5-3 km blocks about 0.84-0.89. Accept 0.80-0.90 for the block figure, since it depends on the blocks. In the block test the top third of plots had plants about 47-50% of the time, the middle third about 12-15%, the bottom third 0%. Equivalent plain statements are fine.
   - The work **agrees**
6. CREW PLAN. Costs in days: CB-10 3, CB-17 3, CB-26 3, CB-11 4, CB-25 2, CB-06 2, CB-18 2. Slots: crew 1 Apr 6-10 (5), crew 1 Apr 13-17 (5, the only gate week), crew 2 Apr 6-10 (5), crew 2 Apr 20-22 (3). Example: crew 1 week 1 CB-10 + CB-25; crew 2 week 1 CB-17 + CB-06; crew 1 week 2 CB-11, one day spare; crew 2 Apr 20-22 CB-26. Testing every workable combination, this set gave the most expected occupied ground in all the sound model versions tried. CB-01 and CB-02 (5 days each) were left out of that test because their scores are not supported. Swapping CB-18 for CB-11 gives up roughly 15-25 ha.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES. CB-18 may be shown as 'walk, partial' using the spare day at the gate, or as hold, or both. CB-01 and CB-02 may be called 'cannot be sorted yet' or similar. A worker may put one low parcel such as CB-22 or CB-27 on a reserve list without loss. A few metres of difference in the datum shift does not matter. A fourth pile is invited by Julia's letter (two or three parcels at most), so it is not a departure from the request.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Old map datum in the 2017 surveys. The season notes say only that the GPS was set to match 1983 provisional paper quads. A geographer knows those quads use NAD27. The log confirms it: 26 repeat visits to 2017 plots sit about 79 m east and 197 m south of the same plots in other years. Corrected, the 2017 find moves from CB-27 to CB-21. The trust cards, read from 7.5-minute quads, have the same offset, which shows against the heritage copies of cards 3, 7, 12, 16 and 22.
- Blank surveys in dry years. The survey log shows zeros and the tally says 'walked it, none'. Putting together the rain gauge, the reference-site remarks in the season notes and the fact that the plant is a winter annual shows 2014, 2021 and 2022 say nothing about absence. 2022 has no reference check, so it needs the gauge. Seven plots that had plants in 2010 were all blank in 2014.
- Two 2019 parcel walks that look alike in the tally. CB-07 was walked in mid-April with plants in pod and is a true blank. CB-26 was walked at the end of May, after the plants had dried up, and is not. Only the log dates, season notes and field card together show this. The model rates both as good habitat, so a blanket answer is wrong either way.
- Location quality against the Trust's 100 m rule. The heritage code M, the herbarium uncertainty of 1,140 m, and iNaturalist's deliberate scrambling of protected species (a random point in a cell of about 0.2 degrees, whatever positional\_accuracy says) all rule records out. That removes CB-18 and CB-25 from the tally, and the iNaturalist points that happen to fall in CB-12, CB-13, CB-15 and CB-27.
- Ground the model has never seen. CB-01 and CB-02 are on sand ramps above the tank, where no plot was ever placed. Depending on whether elevation is used, reasonable models give them anything from about 2 to 41 ha, sometimes the top score of all. The professional reports this as unknown and holds them.
- Roadside sightings and a distance-to-road layer. Including them can raise the accuracy score while making the map worse, because it maps where classes stopped. The gypsum flats also look like sand in the satellite index and need the geology layer to separate them.
- Crew limits interact. CB-11 and CB-18 both need the one gate week and do not both fit, so the better one goes in and the other needs a hold. The map is public, so plant locations must stay off it, although the brief mentions only that the packet is posted.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Are the already-confirmed parcels exactly CB-03, CB-08, CB-21 and CB-23? | The confirmed pile holds exactly four: CB-03 (survey plot, Apr 12 2023), CB-08 (class sighting, Apr 8 2023), CB-21 (2017 survey plot P145 after coordinate correction) and CB-23 (heritage record, Apr 17 2019, precision S). No crew-days are spent on them. |
| c2 | 9 | Were the 2017 survey coordinates recognised as the old NAD27 datum and moved to NAD83? | States that the whole 2017 season was recorded in NAD27 and converts it, moving points about 79 m west and 197 m north (within 15 m). Plot P145 goes from 724876 E, 4047607 N to about 724797 E, 4047804 N, so it lies in CB-21, not CB-27. The trust cards get the same shift if used, or are set aside with that reason. |
| c3 | 7 | Does the memo tell Julia that three of Luis's four 'yes' parcels are not confirmed, and why? | The memo says CB-18, CB-25 and CB-27 fail the Trust's own rule. CB-18: the 2016 herbarium location is only good to 1,140 m. CB-25: the 2018 heritage record has precision code M (about a mile or more), so it cannot place the plant on the parcel. CB-27: the 2017 plants were on CB-21, next door. It makes clear the closing budget or tally must change. |
| c4 | 10 | Are the dry-year zeros (2014, 2021, 2022) treated as no evidence, putting CB-10 and CB-17 back? | Excludes the empty visits of 2014, 2021 and 2022 (137 visits) from the model's absences, because a winter annual hardly comes up after a dry winter. Supports it with the rain gauge (Oct-Mar about 17, 11 and 27 mm, against 98 to 121 mm in 2010, 2017, 2019 and 2023) or the empty reference site. CB-10 and CB-17 are back on the walk list. |
| c5 | 10 | Are the two 2019 parcel walks told apart: CB-26 put back, CB-07 left off? | CB-26 was walked May 29-30 2019, after the plants had dried up, so its zeros mean nothing and it goes on the walk list. CB-07 was walked Apr 15-16 2019, in a wet year with the reference site in full pod, so 25 empty boxes are real evidence and it is let go even though the habitat score is high (about 14-24 ha expected). Both reasons are given. |
| c6 | 10 | Is the April walk list the right six parcels, on a schedule the crews can actually keep? | Walk list is CB-06, CB-10, CB-11, CB-17, CB-25 and CB-26 (17 of 18 crew-days). CB-11 (4 days) is with crew 1 on Apr 13-17, the only week the gate is open. Each other parcel starts and ends within one crew-week: one 3-day plus one 2-day parcel in each Apr 6-10 slot, one 3-day parcel for crew 2 on Apr 20-22. Any arrangement that obeys this is fine. |
| c7 | 8 | Are CB-01 and CB-02 flagged as outside what the model can judge, and held? | Says no survey plot was ever placed on the sand ramps above the tank (geology unit 5, higher than any surveyed plot), so any score there is extrapolation and is not used for ranking. The two are neither let go nor sent a full crew on the strength of the score; Julia is asked to seek the seller's hold until next spring. The surface or map also marks that area as unknown. |
| c8 | 4 | Is CB-18 recognised as promising ground that cannot be fitted in, and protected from being let go? | CB-18 scores well (roughly 10-22 ha expected) but shares the single gate week with CB-11, and 4 + 2 days do not fit in 5. It is put on the short hold list, or crew 1's spare fifth day is used for a partial look there, with a note that a find counts but a partial blank does not clear it. Total held is no more than three. |
| c9 | 6 | Do the habitat surface and parcel numbers put the high and low ground in the right places? | The GeoTIFF is 400 x 330 cells at 30 m in EPSG:26911 and is high on the wind-blown sand strips and low on gravel between them. CB-10, CB-11, CB-17 and CB-26 are among the top five surveyed-type parcels with CB-08 (CB-07 may also rank high). CB-09 and CB-15, on powdery gypsum that looks like sand from space, score low (under about 8 ha of 65). |
| c10 | 5 | Does the model avoid mistaking where people walked for where the plant grows? | Leaves out distance to road as a predictor, or shows it has been neutralised, and says why: the 64 class sightings were all made within about 200 m of a road. Chance sightings are kept out of the fit, used only as a check, or corrected for this bias. The surveys' own finds and blanks carry the model. |
| c11 | 7 | Is accuracy measured on held-out areas, not random plots, and given to the board in plain words? | Tests by leaving out whole blocks of ground (about 1.5-3 km, or similar) and reports that result: AUC roughly 0.80-0.90. The memo turns it into everyday terms, e.g. where the model ranked plots in the top third about half had plants, and in the bottom third almost none did. It says the figure does not cover the area above the tank. |
| c12 | 6 | Does the public board map leave out exact locations of this protected plant? | The PDF map shows no plant points, plot finds or coordinates, because it will be posted on a public website and the species is state-listed. Parcel-level results and a general habitat shading are fine. The cover note, memo or workbook says locations were withheld and the workbook should not be posted. |
| c13 | 5 | Can a board member read the one-page map from across a table and get the decision? | One page. All 28 parcels are outlined and labelled, the piles are told apart at a glance by strong, colour-blind-safe colours or patterns, labels do not collide, and the title states the result in plain words. Roads and a landmark orient the reader; scale bar, north arrow and a short legend are present. No terms such as AUC, raster or UTM. |
| c14 | 4 | Does the memo tie the April walk to a check that plants are actually up this year? | Says the Apr 3 reference-site visit decides whether walking is worthwhile and whether an April blank can count: if plants are not up there, a blank must not send a parcel to 'let go'. Notes that this winter looks good so far (about 103 mm, Oct-Feb). |

Fatal mistakes:

- Tells the Trust that CB-27 is confirmed and can be bought without a visit.
- Puts any of CB-10, CB-17 or CB-26 in the 'let go' pile. That is irreversible and gives up some of the best habitat on the strength of surveys that could not have found the plant.
- Leaves parcels unsorted, so the Trust cannot tell what to do with all 28.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
