# Model wetland water levels and choose overflow height

[All jobs](../../../README.md) › [Science](../../README.md) › [Environmental Restoration Planners](../README.md) › demanding assignment for O\*NET task 16868

> **O\*NET task:** Create environmental models or simulations, using geographic information system (GIS) data and knowledge of particular ecosystems or ecological regions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a daily water-level model of a drained Indiana basin, test five overflow heights, map the predicted wetland communities, and report the creditable acres. |
|:---|:---|
| Employer (invented) | Whetzel Trace Mitigation Partners, LLC, Indianapolis, IN |
| To hand over | Runnable model (Excel, Python or R), community grid (.asc), one-page PDF map and Word memo of up to three pages |
| Time a person needs from scratch | **56 hours** (three estimates: 52, 56, 60) |
| Left for a person after the AI | **55 minutes**, so 98.4% of a person's time is saved (three judges: 30 minutes, 55 minutes, 55 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Whetzel Trace Mitigation Partners · #hasler-bottoms** · Monday, May 11, 2026
>
> **Kathryn Santiago** 9:04 AM  
> Good morning! I hope the weekend was kind to you. I have a good one for you, and I've been saving it because I trust you with it.
>
> We need to pick the overflow height at Hasler Bottoms. Lucas has five candidates on his outlet sheet. Could you build us a day-by-day water level model of the basin, get it matching the wells, then run it through the full weather record for today's conditions and for each of the five heights with the tile gone?
>
> **Kathryn Santiago** 9:07 AM  
> What I need back:  
> • the model itself, in .xlsx or as Python or R, so Lucas can rerun it  
> • a grid of the predicted communities at the height you recommend, .asc, same cells as Lucas's DEM, Exhibit D codes
> • a one-page map of that, PDF  
> • a memo to Frances and me, .docx, three pages at most: which height and why, re-establishment acres for today and all five heights, acres by community at your pick, how well the model fits, and how sure you are
>
> **Frances Morrison** 9:15 AM  
> Hi! Happy Monday 😊 I have 31 acres of re-establishment penciled into the draft prospectus. Could the memo tell me whether to keep that number or what to put instead? It goes to the review team on the 29th and I'd love to only say it once.
>
> **Austin Nunez** 9:21 AM  
> Field notes are all typed up and the loggers are downloaded through the end of April. It was fun watching that place fill up this spring!
>
> **Kathryn Santiago** 9:26 AM  
> Everything we have is in the folder: terrain, map layers, Lucas's survey, wells and logs, weather, Rosa's pool memo, Ruben Olson's email, the outlet sheet and the draft instrument. Ruben's been lovely about all this and I'd like to keep it that way. Same goes for Rosa's pool.
>
> Friday the 22nd would be perfect. Thank you so much, truly.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EW-2\_amphibian\_memo\_2026-04-24.docx](inputs/EW-2_amphibian_memo_2026-04-24.docx) · Word document, 37 KB
- [GIS\_readme.txt](inputs/GIS_readme.txt) · text, 2 KB
- [draft\_instrument\_v3\_excerpt.docx](inputs/draft_instrument_v3_excerpt.docx) · Word document, 38 KB
- [field\_notes\_2025-2026.docx](inputs/field_notes_2025-2026.docx) · Word document, 38 KB
- [hasler\_dem\_10ft.asc](inputs/hasler_dem_10ft.asc) · ASC file, 328 KB
- [hasler\_layers.geojson](inputs/hasler_layers.geojson) · map data, 15 KB
- [olson\_email\_2026-04-21.eml](inputs/olson_email_2026-04-21.eml) · email, 1 KB
- [outlet\_OS-1\_concept\_sheet.pdf](inputs/outlet_OS-1_concept_sheet.pdf) · PDF, 3 KB
- [rtk\_survey\_2025-11.csv](inputs/rtk_survey_2025-11.csv) · CSV table, 4 KB
- [water\_levels\_2025-2026.csv](inputs/water_levels_2025-2026.csv) · CSV table, 15 KB
- [weather\_daily\_2005-2026.csv](inputs/weather_daily_2005-2026.csv) · CSV table, 167 KB
- [well\_installation\_logs.pdf](inputs/well_installation_logs.pdf) · PDF, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [hasler\_communities\_crest\_721.5.asc](output/hasler_communities_crest_721.5.asc) · ASC file, 151 KB
- [hasler\_communities\_map\_crest\_721.5.pdf](output/hasler_communities_map_crest_721.5.pdf) · PDF, 212 KB
- [hasler\_crest\_memo.docx](output/hasler_crest_memo.docx) · Word document, 163 KB
- [model/hasler\_basin\_model.py](output/model/hasler_basin_model.py) · Python code, 25 KB
- [model/model\_parameters.csv](output/model/model_parameters.csv) · CSV table, 1 KB
- [model/model\_parameters\_first\_fit.csv](output/model/model_parameters_first_fit.csv) · CSV table, 1 KB
- [model/README.txt](output/model/README.txt) · text, 4 KB
- [model/results/daily\_levels.csv](output/model/results/daily_levels.csv) · CSV table, 1.0 MB
- [model/results/fit\_daily.csv](output/model/results/fit_daily.csv) · CSV table, 31 KB
- [model/results/fit\_statistics.csv](output/model/results/fit_statistics.csv) · CSV table, 1 KB
- [model/results/scenario\_summary.csv](output/model/results/scenario_summary.csv) · CSV table, 1 KB
- [model/results/sensitivity.csv](output/model/results/sensitivity.csv) · CSV table, 1 KB
- [model/results/uncertainty\_B.csv](output/model/results/uncertainty_B.csv) · CSV table, 1 KB
- [model/results/yearly\_levels.csv](output/model/results/yearly_levels.csv) · CSV table, 4 KB

hasler\_communities\_map\_crest\_721.5.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="hasler_communities_map_crest_721.5.pdf, page 1" width="420"></a>

hasler\_crest\_memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="hasler_crest_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Kathryn, Frances: the memo, map, community grid and model are ready. Set the overflow at 721.5 ft (Alternate B).
>
> **Frances:** replace 31 with **22 acres**. The site can't reach 31 at any height, because only 27.7 acres of hydric soil are eligible under Section 5. The model gives 23.0 acres at 721.5. About 0.6 of that already meets the hydrology standard today, and I rounded down because of the ten percent shortfall rule. The memo has a sentence you can paste in.
>
> | Crest | Re-establishment acres | What decides it |
> |---|---|---|
> | Today | 0.6 | – |
> | A, 721.0 | 18.0 | Safe, but gives up 5 acres |
> | **B, 721.5** | **23.0** | Clear of Ruben's tile and, in normal operation, Rosa's pool |
> | C, 722.0 | 25.4 | Basin water, with the dugout's sunfish, reaches the pool in 14 of 21 years |
> | D, 722.5 | 26.9 | Ruben's tile under water up to 93 days at a stretch |
> | E, 723.0 | 26.4 | Same problem, for longer |
>
> **How sure I am:**
> - **Height:** I'm confident in it. On 79 days of well data the model had not seen, it was typically off by 0.06 ft.
> - **Acres:** I expect 21 to 25 at B, nine times in ten. Nearly 11 of those acres sit on ground higher than any of our wells.
> - **Leakage:** If the finished basin leaks at three times the rate seen in the plug test, B drops to about 14 acres.
>
> **Before you share it:**
> - **Dugout:** In an extreme cloudburst, B could still top the low point into Rosa's pool for a few hours, on 2 days in the 21-year record. I recommend filling or draining the dugout before the tile comes out.
> - **Rosa:** The pool may dry out less often in late summer. Our wells can't settle that, so she should weigh in.
> - **Ruben:** His terms aren't in the draft instrument yet. The memo suggests wording for Exhibit H.
> - **Gas easement:** About 0.9 acre of it will turn wet, so Crossroads Gas should hear from you first.
> - **Data I changed:** I lowered the LiDAR 0.78 ft in the canary grass to match Lucas's survey. I also read the 4.60 inches on 1 March 2015 as 0.46. Carol could check that one, but B's acres don't change either way.
>
> I left the memo's From and Date lines blank for you. Lucas can start with the README in the model folder.
>
> Files are in output/:
> - hasler_crest_memo.docx
> - hasler_communities_map_crest_721.5.pdf
> - hasler_communities_crest_721.5.asc
> - model/

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The recommended height, model, grid and map are sound and the model reruns cleanly. But the acreage for the prospectus rests on a safety check it narrowly fails once already-wet ground is removed, so that passage needs correcting.
  - Recheck the 22-acre claim without the 0.6 acre already wet, decide between 22 and 21, and correct the safety sentence, range and odds in the memo and message. (30 minutes)
- **55 minutes** (counts). The overflow height is well supported and the model, grid and map are usable. But the reason given for the prospectus acreage is wrong on a rule that can suspend credit sales, so it needs correcting first.
  - Correct the claim that 22 acres survives the driest five years; it narrowly fails. Then decide whether the prospectus says 22 or slightly less, and match the wording everywhere. (25 minutes)
  - Restate the likely range as about 20 to 24 acres and the shortfall risk as 1 in 6, and say both assume leakage stays under 1.5 times the test rate. (20 minutes)
  - Add a note to the map and memo tables that the 23.0 acres includes 0.6 acre already wet, which earns no credit. (10 minutes)
- **55 minutes**. The recommended height, model, grid and map are sound and well tested. But the one acreage going to the review team rests on a safety check that narrowly fails when done properly, so that passage needs correcting first.
  - Correct the memo's case for 22 acres: without the already-wet ground, the driest five years just miss the limit. Then confirm 22 or drop to 21, and fix the range and odds. (40 minutes)
  - Add a note to the map and the memo's acreage tables that the 23.0 acres include 0.6 acre already wet, which earns no credit. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says a 22-acre claim survives the ten percent shortfall rule because the driest five years still give 20.2 acres. That figure includes 0.6 acre already wet. Without it they give 19.7, just under the 19.8 trigger, so 22 narrowly fails. *(reasoning or advice)*
2. The stated odds also count the 0.6 acre that earns no credit. The likely range should be about 20 to 24 acres, not 21 to 25. The chance of 22 falling short is about 1 in 6, not 1 in 8. *(fact or figure)*
3. The "nine times in ten" acreage range assumes leakage never exceeds 1.5 times the rate seen in the plug test. The memo never says so, though it warns that tripled leakage would cut the result to 13.9 acres. *(reasoning or advice)*
4. The map and tables label 23.0 acres as re-establishment, including 0.6 acre already wet, which the memo says earns no credit. The map does not mention this, so it conflicts with the 22 acres proposed for the prospectus. *(fact or figure)*

Slips that would do no harm:

1. The memo cites a second model version in which the vernal pool's late-summer drying does not change. That version is not in the delivered script, settings or results, so the engineer cannot rerun or check it. *(missing)*
2. The memo and message say 27.7 acres of suitable soil are left to count. That includes a ring around the vernal pool that the work itself excludes as already wet. The model's own ceiling is 27.1 acres; 31 is still impossible. *(fact or figure)*

The verdict: The overflow height of 721.5 ft is well supported by a daily model that closely matches the wells, and 31 acres is rightly rejected. But the safety margin claimed for 22 acres is overstated, because ground already wet was left in the comparison.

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
| What it does best | It picks the right height by catching the false LiDAR ground at the pool, backed by a tested daily model that reruns cleanly. | It picks the right height, catching the laser-survey error over the canary grass that makes the next height up look safe for Rosa's pool. | It picks a defensible height from a model that reruns cleanly, catching the false LiDAR ground, the fish risk to the pool and the neighbor's tile limit. |
| What holds it back | The safety margin claimed for 22 acres wrongly includes 0.6 acre that earns no credit, so the odds are slightly too rosy. | The safety margin claimed for 22 acres is slightly overstated, because the dry-year figure and odds include 0.6 acre that earns no credit. | The safety margin behind 22 acres is overstated, because 0.6 acre of already-wet ground was left in the shortfall test and the odds. |
| Why this grade | Everything asked for is here and usable. The height is right, the neighbor and pool are protected, and 31 acres is firmly replaced. The slips shave the stated confidence but leave both main answers standing. | The model reran and reproduced its results and map grid exactly. The height is right, the neighbor and pool are protected, and 31 acres is corrected to a usable 22. The errors thin the margin without changing either decision. | The height is right and well argued, the model reran to identical results, and Frances gets a usable number. The shortfall odds are slightly rosy, but most professionals would miss bigger things, such as the false ground level. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reran the model on inputs/: scenario, fit, yearly, daily, sensitivity and uncertainty tables and the B grid all reproduce exactly
- Ran --grid 721.3, --grid today and --also 721.7, all fine; --calibrate refit returned near-identical parameters
- Checked the .asc: same cells as the DEM, Exhibit D codes, and acres by community match the memo and map
- Checked eligibility: 27.7 ac of hydric soil after taking out EW-1, EW-2, the easement and the dugout is right
- Checked survey points: 722.11 pool low point, 722.40 Olson invert, 720.62 swale high point and the 0.78 ft canary grass offset (17 shots) are right
- Checked robustness: B stays below 722.11 with ET +/-10% and leakage x2, C tops it in at least 7 years, and D floods the tile for 39 days or more; claims hold
- Checked the cloudburst claims: B tops the low point on 2008-11-16 and 2020-05-07 for about 4 to 5 hourly steps, by about 0.15 ft at most; essentially right
- Checked the growing season, 28F dates, 1 March 2015 entry, 19 missing rain days and 14 missing temperature days: all right
- Recomputed the driest-five-years test net of ground that is already wet: the 22-acre claim fails it
- Looked at the map and all three memo pages: legible, within the page limits, tables agree with the model

Inspector 2:

- Reran the submitted model on inputs/: scenario, yearly, daily and fit tables and the community grid reproduced byte for byte. The sensitivity and uncertainty tables also match.
- Ran --grid 721.3, --also, --sensitivity and --calibrate: the options work, and the refit returns essentially the same parameters.
- Fit: held-back error is 0.057 ft over 79 days, final error is 0.034 ft, worst day is 0.17 ft, and tile flow is 0.40 and 0.41 cfs. All match the memo.
- Input traps were handled correctly: LiDAR bias in canary grass (0.78 ft on 17 shots), W-3 screened in the sand, plug failure dates, the 4.60 in. rain entry, missing rain days, the 722.11 low point and the 722.40 tile outlet.
- Grid: header matches the DEM, codes are 0 to 4, and the acres by community, EW-1, EW-2, easement, dugout and non-hydric soil match the memo table.
- Crest choice: C tops the pool's low point in 14 of 21 years. D covers Ruben's tile for up to 93 days. B stays clear of both in daily runs with ET changed 10 percent and leakage at 1.5, 2 and 3 times.
- Cloudburst test: B tops 722.11 ft on 16 Nov 2008 and 7 May 2020, peaking at 722.21 and 722.26 ft, as stated.
- Five-year windows at B: the gross figure is lowest at 20.25 acres (2008-12 and 2009-13). Net of ground already wet today it is 19.69 acres, which is below the 19.8 acre trigger for a claim of 22.
- Viewed the map and all three memo pages: legible, within page limits, and figures agree with the tables.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RECOMMENDATION: 721.5 ft; about 23.5 acres of re-establishment in place of 31.
   - The work **agrees**
2. REFERENCE MODEL. One water level for the whole basin, because W-1, W-2 and W-4 agree to about 0.1 ft. Daily balance solved in short steps. Inputs: rain on the basin floor (about 51 ac) and curve-number runoff from about 80 ac of upland. Losses: evapotranspiration from temperature (Hargreaves, about 43 in a year before the crop factor), seepage in proportion to the height above the deep sand level (W-3, about 716 ft), tile flow in proportion to the height above the tile (about 716.4 ft), and weir flow 3.0 x L x h^1.5. Storage comes from the corrected terrain plus drainable porosity 0.08 (the well log gives 0.07 and 0.09). Today's outlet is the swale at 720.6 ft, 15 ft wide. Best fit: seepage 0.0092 in/day per ft, tile 0.05 in/day per ft, curve number 79, evapotranspiration factor 0.83; fit error 0.03 ft. Other sound set-ups give errors up to about 0.2 ft and are fine.
   - The work **agrees**
3. RESULTS. For each height: water level held for 14 days in the median year; re-establishment acres; typical and highest yearly peak; years of 21 in which the peak passes 722.07 ft.<br>721.0: 720.80; 19.5 ac; 721.3 and 721.6; 0 years.<br>721.5: 721.27; 23.8 ac (23.5 without 0.3 ac of dugout); 721.7 and 722.0; 0 years.<br>722.0: 721.78; 26.5 ac; 722.1 and 722.4; 14 years.<br>722.5: 722.09; 27.3 ac; 722.4 and 722.9; 16 years; tile outlet under water about 30 days in an average year, longest spell 85 days.<br>723.0: 722.13; 27.3 ac; 722.4 and 723.2; 16 years; about 70 days in an average year.<br>Today: 718.98; about 1 ac outside EW-1 (about 4.8 ac wet in all).<br>A spot meets the wetland test if its ground is no more than 1.0 ft above the 14-day level. All creditable ground in the basin comes to 27.4 ac.
   - The work **agrees**
4. RANGE. Repeating the work with a different evapotranspiration method, soil storage from 0.05 to 0.12, a smaller basin floor, constant seepage or a different root depth gave 23.1 to 24.8 ac at 721.5 ft and 25.7 to 27.0 ac at 722.0 ft. The pool was joined in 10 to 18 years of 21 at 722.0 ft and in none at 721.5 ft. The choice never changed.
   - The work **agrees**
5. COMMUNITIES at 721.5 ft, creditable acres: bottomland forest 8.9, wet meadow 2.2, emergent marsh 12.4. Other sound set-ups give 8.9 to 9.4, 2.2 to 4.3 and 9.8 to 13.0.
   - The work **agrees**
6. WARNING FOR MARKERS. Using the raw grid and simply counting creditable ground below crest plus 1 ft gives 23.9 ac at 721.5 ft, because two errors cancel. That earns the acre points in c9 only if a daily model stands behind the number; c2 and c3 are marked separately. The raw grid with a sound model gives about 21.3 ac.
   - The work **does not give this**: A marking note, not a requested result; the work corrected the grid and ran a daily model.
7. ACCEPTABLE ALTERNATIVES. Subtracting the roughly 1 ac that already meets the test today (about 22.5 ac) is fine if explained. Suggesting a low soil ridge by the pool as a later option is good, as long as 721.5 ft is the pick for now. Saying the gas company needs to know about water over its easement is a sensible extra, not required.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- LiDAR reads the top of matted reed canary grass, not the soil. Where: compare rtk\_survey (GS shots, DESC = RCG) with the DEM and the cover\_2025 layer. The grid is about 0.8 ft too high there and right elsewhere. A professional corrects that area only. It hides both about 2.5 acres at 721.5 ft and the true height of the low ground by the pool (722.1 ft, not 722.7).
- The pool connection decides the height. It takes the survey, the outlet rating, the modeled storm peaks, the dugout fish in Rosa's memo and knowledge of vernal pools. 722.0 ft looks safe on paper because it is below 722.1 ft, but storm water stands above the crest and joins the two in about half the years or more.
- The wells were recorded mostly with the tile running. The plug test in the field notes, with a slipped plug from 11 to 18 February 2026, is what allows tile drainage and natural seepage to be told apart. One loss rate for the whole record fits badly and predicts far too little water (about 5 acres).
- W-3 is not a water-table well. Only its installation log shows the 9 to 11 ft screen below till. Averaging it in lowers predicted acres at 721.5 ft to about 20.
- The instrument names the Corps technical standard but does not spell it out. The worker must know 14 days in a row, 12 inches, growing season, 5 years in 10. Spring 2025 (March to May) had about 18 inches of rain, second wettest of 21 springs, so the monitoring year cannot stand in for a normal year.
- Wet ground is not all creditable ground. Non-hydric soil, EW-1, EW-2, the easement and open water come out. The 31 acres is close to all ground in the parcel below 722.5 ft on the raw grid. At 722.0 ft and above, more water mostly wets non-hydric soil, so acres level off near 27.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Memo recommends one overflow height, 721.5 ft, for the right reasons. | Recommends alternate B, 721.5 ft, and explains it as a trade: it gives up about 2 to 4 acres against 722.0 ft in order to keep the basin from joining the vernal pool EW-2, and it also keeps Olson's tile clear. |
| c2 | 8 | States the height of the low ground between the basin and pool EW-2 as about 722.1 ft. | Gives 722.0 to 722.15 ft, taken from the survey shots in the canary grass swale (points 175 to 183, highest 722.11) or from a corrected terrain grid, and says the raw LiDAR grid shows it too high (about 722.7 ft). The staff gauge levelling off near 722.1 ft is good extra support. |
| c3 | 7 | Lowers the LiDAR terrain in the reed canary grass before computing areas. | Compares survey shots with the grid by cover type, finds the grid about 0.8 ft too high in canary grass (0.7 to 0.9) and close to zero elsewhere, and corrects only the canary grass area in the model and in the acres. |
| c4 | 8 | Compares modeled storm peaks, not just the crest height, with the pool connection. | Reports yearly peak water levels above the crest. At 721.5 ft the typical yearly peak is about 721.7 and the highest about 722.0, so no or almost no year reaches 722.1. At 722.0 ft the typical peak is about 722.1 to 722.2 and the basin joins the pool in roughly half of the 21 years or more (accept 10 to 18), mostly March to May. |
| c5 | 7 | Explains why joining the basin to pool EW-2 would ruin it for salamanders and wood frogs. | Makes both links: (1) green sunfish, bullheads and bullfrogs in the dugout would reach the pool once the flooded basin meets it, and they eat eggs and larvae; (2) these amphibians need a fish-free pool that holds water from about March into late June or July and then dries in most years. Uses the dugout catch from Rosa's memo. |
| c6 | 9 | Separates tile drainage from natural losses using the winter plug test, then removes only the tile. | Fits the model with the tile off for 9 Dec 2025 to 10 Feb 2026 and 18 Feb to 12 Apr 2026 and on at other times, including the week of 11 to 18 Feb when the plug slipped. The restored runs drop the tile loss and keep natural seepage (about 0.03 to 0.07 inch a day with the basin full). |
| c7 | 6 | Leaves well W-3 out of the water-table fit and says why. | Recognizes from the installation log that W-3 is screened 9 to 11 ft down in sand below dense till and sealed above, so it reads pressure in a deeper layer and not the water table (on average about 2.7 ft lower than W-1). Fits to W-1, W-2 and W-4. Using W-3 as the lower level that drives seepage is also correct. |
| c8 | 9 | Applies the Corps wetland hydrology test correctly over the full weather record. | States and uses all four parts: water at the surface or within 12 inches of it, for 14 or more days in a row, in the growing season, in at least half of years (5 in 10). Runs all complete seasons, 2005 to 2025. Growing season justified, for example by median 28 F dates, about 16 April to 26 October; a defended start from late March on is acceptable. |
| c9 | 9 | Re-establishment acres are right for today and all five heights. | At 721.5 ft: 22.5 to 25 acres (reference 23.5 to 23.8). Others: today 0 to 2; 721.0 ft 18.5 to 20.5; 722.0 ft 25.5 to 27.2; 722.5 ft 26 to 27.5; 723.0 ft 26.5 to 27.5. These count only hydric soil inside the parcel and leave out EW-1, EW-2, the pipeline easement and open water. |
| c10 | 6 | Tells Frances plainly to replace the 31 acres, and with what. | Says to replace 31 with one figure near 23 to 24 acres (22 to 25 accepted), and says that no height reaches 31 because only about 27 acres of creditable ground lie in the basin. Full marks also need the consequence: a shortfall over 10 percent suspends credit sales (Section 5.6). |
| c11 | 4 | Tests each height against Ruben Olson's tile outlet at 722.40 ft and his two-day limit. | Shows 721.0, 721.5 and 722.0 ft pass, and that 722.5 and 723.0 ft fail because water stays above 722.40 ft for weeks at a time in many years (about 10 of 21 or more). |
| c12 | 5 | Says honestly how sure the result is and what could change it. | Reports fit error in feet for the water-table wells (0.3 ft or better), varies at least two uncertain inputs (seepage, soil storage, evaporation, runoff or ground error), shows the resulting acre range, and says whether the 721.5 ft choice holds. Mentions at least one real limit, such as one plug winter, a very wet spring 2025 or daily time steps hiding short peaks. |
| c13 | 6 | The .asc grid lines up with the DEM and its community acres are right. | Grid is 240 columns by 200 rows with the same corner (281400, 1561200), 10 ft cells and codes 0 to 4. Creditable acres at 721.5 ft: bottomland forest 8 to 10, wet meadow 2 to 5, emergent marsh 9.5 to 13.5. Marsh sits in the middle, then meadow, then forest at the rim. Memo, map and grid agree. |
| c14 | 5 | The map and memo could go to the review team with little or no editing. | Map is one page with legend, scale bar, north arrow, date, parcel line, existing wetlands, easement, outlet and pool, and the communities are easy to tell apart. Memo is three pages or fewer, opens with the height and the acre figure, and has one clear table comparing all heights. |

Fatal mistakes:

- Recommends 722.5 or 723.0 ft, which floods both the vernal pool and the neighbor's tile outlet.
- No working model is handed over, or it cannot be rerun, or its restored runs still contain the tile drain.
- Tells Frances that 31 or more acres of re-establishment can stay in the prospectus.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
