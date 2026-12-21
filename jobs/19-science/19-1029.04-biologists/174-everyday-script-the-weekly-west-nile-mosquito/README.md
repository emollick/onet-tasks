# Script the weekly West Nile mosquito surveillance workbook

[All jobs](../../../README.md) › [Science](../../README.md) › [Biologists](../README.md) › everyday assignment for O\*NET task 174

> **O\*NET task:** Program and use computers to store, process, and analyze data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a rerunnable script that cleans trap, identification and lab data and produces the season's West Nile surveillance workbook and a chart for a mosquito-monitoring client. |
|:---|:---|
| Employer (invented) | Piney Branch Vector Ecology, Washington, DC |
| To hand over | Python or R script with corrections list, Excel workbook and PNG chart |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 16) |
| Left for a person after the AI | **60 minutes**, so 92.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 60 minutes, 60 minutes, 70 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Deborah Schmidt <deborah.schmidt@pineybranchvector.com>  
> **To:** Selam Yazzie <selam.yazzie@pineybranchvector.com>  
> **Cc:** Mason Kealoha <mason.kealoha@pineybranchvector.com>  
> **Date:** Thursday, August 20, 2026, 9:12 AM  
> **Subject:** East Grounds mosquito data through week 32
>
> Good morning Selam,
>
> Thank you for getting all those spare batteries tested and labeled in last week's heat. I owe you a cold drink.
>
> The lab sent the last of the week 32 pools yesterday, so the East Grounds season is complete through August 15. Mason has been building the weekly West Nile numbers by hand in Excel, and now that he's in the field four days a week I'd love to have that done by a script we can rerun every Thursday when the new exports arrive.
>
> Could you please send me:
>
> 1. The script, in Python or R, whichever you prefer. It should read the trap log, Nadia's bench sheet, the lab results and the reference tables, take the report week as a setting, and build everything below. Include the corrections list it reads (.csv), and put a few lines at the top on how to run it, since Mason and Alexis will be using it too.
> 2. The season workbook it produces for weeks 21 to 32 (.xlsx), with the tabs listed in section 7 of the SOP. Site status should be for week 32.
> 3. One chart (.png) of this season's weekly vector index against the five-year mean. I'll put it straight into my slides for Christine Tesfaye at the East Grounds Partnership.
>
> The SOP has the rules and formulas. The interim table for weeks 21 to 26 went to Christine in July and nothing in those weeks has changed since, so your numbers should match it.
>
> Monday morning would be perfect, as I talk with Christine on Tuesday and she'll want to know which sites need treatment.
>
> Thank you so much. This will make everyone's Thursdays better.
>
> Warmly,  
> Deborah
>
> Deborah Schmidt  
> Surveillance Program Lead, Piney Branch Vector Ecology  
> Washington, DC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ID\_bench\_sheet\_2026.xlsx](inputs/ID_bench_sheet_2026.xlsx) · Excel workbook, 20 KB
- [SOP-DM-04\_data\_handling\_and\_indices.docx](inputs/SOP-DM-04_data_handling_and_indices.docx) · Word document, 39 KB
- [interim\_table\_wk21-26\_issued.xlsx](inputs/interim_table_wk21-26_issued.xlsx) · Excel workbook, 6 KB
- [lab\_pool\_results\_2026.csv](inputs/lab_pool_results_2026.csv) · CSV table, 45 KB
- [reference\_tables.xlsx](inputs/reference_tables.xlsx) · Excel workbook, 9 KB
- [trap\_log\_2026.csv](inputs/trap_log_2026.csv) · CSV table, 31 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [corrections.csv](output/corrections.csv) · CSV table, 1 KB
- [East\_Grounds\_season\_2026\_wk21-32.xlsx](output/East_Grounds_season_2026_wk21-32.xlsx) · Excel workbook, 148 KB
- [East\_Grounds\_vector\_index\_2026\_wk32.png](output/East_Grounds_vector_index_2026_wk32.png) · picture, 243 KB
- [east\_grounds\_weekly.py](output/east_grounds_weekly.py) · Python code, 48 KB

East\_Grounds\_vector\_index\_2026\_wk32.png:

<a href="preview/1.webp"><img src="preview/1.webp" alt="East_Grounds_vector_index_2026_wk32.png, page 1" width="420"></a>

Covering note. The graders had it too.

> Deborah,
>
> I've built the script, its corrections list, the week 21 to 32 workbook and the chart. Your July table for weeks 21 to 26 matches on every number.
>
> **For Christine on Tuesday**
>
> The week 32 vector index is 0.428, which is **Watch**. That is 2.4 times the five-year mean of 0.176. It peaked in week 30 at 0.554 (Response) and was 0.483 in week 31.
>
> | Level | Sites |
> |---|---|
> | 3: adulticide consult | Kenilworth Lane Community Farm, Fort Dunmore School Campus (two positive pools each) |
> | 2: larvicide and source check | Holly Lane Cemetery, St. Verena, Langley Run, Monastery Court, Poplar Bend, River Terrace* |
> | 1: routine | South Dock Boatyard, Oxon Meadow Park |
>
> - ***River Terrace:** its gravid trap was found overturned in week 32. It has no density, and its level comes from pools alone.
> - **Holly Lane:** it is level 2 on mosquito numbers only (67 per gravid trap-night), with no positive pools. One pool of 21 from week 31 was never tested because the tube cracked. A positive there would still have left it at level 2.
> - **The week 32 index leans on one pool:** a single positive *Culex salinarius* pool from River Terrace adds 0.093 of the 0.428. Only 31 of that species were tested, so its infection rate is very uncertain. The level would be Watch without it.
>
> **Corrections to confirm with Nadia and Mason**
> - **HCL-B-0804** on the bench sheet is read as HLC-B-0804. The site letters were swapped, and the lab pool matches.
> - **Oxon Meadow's two July 16 collections** are read as July 17, on both the bench sheet and the lab results. The storm delayed pickup, and the vials were already labeled 0716.
>
> The late tablet syncs also changed two traps from OK to failed: the Holly Lane light trap (July 14) and the Langley Run gravid trap (August 4). As the SOP says, they are out of abundance but their pools still count. The Data notes tab lists every change and exclusion.
>
> **Running it on Thursdays**
>
> Keep the script, the corrections list and the exports in one folder, then run `python east_grounds_weekly.py --week 33`. If a record doesn't join, it stops, names the record and writes nothing until a line is added to the corrections list. If lab pools look missing or an issued number has moved, it warns you but still finishes. I tested it on altered copies of the data, including a mock week 33.
>
> I added Action and Basis columns to Site status so you can see why each site has its level. I also drew the Watch and Response lines on the chart.
>
> Files are in output/:
> - east_grounds_weekly.py
> - corrections.csv
> - East_Grounds_season_2026_wk21-32.xlsx
> - East_Grounds_vector_index_2026_wk32.png

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 60 minutes | 2 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script reran cleanly and reproduced the workbook, matched the July table, and followed the written rules for site treatment. The week 32 chart is slide-ready. Crowded date labels appear only in late September and mislead nobody.
- **Nothing** (counts). The script reruns cleanly, matches the table already issued, and gives site treatment levels that follow the written rules. The week 32 chart is clear. Crowded date labels appear only in the season's last weeks.
- **Nothing**. The script runs, reproduces the workbook, and matches the figures already issued. Site levels follow the rules and the week 32 chart is clean. Crowded date labels appear only from week 38 and mislead nobody.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The script prints a full-size date under every week on the chart. From week 38 neighbouring dates run into each other, such as May 24 and May 31. Labels should thin, shrink or rotate as weeks are added. The week 32 chart is fine. *(layout or craft)*

The verdict: The script runs cleanly, reproduces the handed-in workbook and chart, matches the issued July table, and gets the week 32 index and site treatment levels right. The only flaw is cosmetic: chart date labels will collide from week 38.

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
| What it does best | It catches every mislabeled, duplicate and superseded record, matches the issued table exactly, and shows why each site got its treatment level. | It follows every procedure rule, matches all 144 issued values, and stops with a plain explanation when records do not join. | The numbers are right, match the issued July table in full, and every correction, duplicate and excluded pool is traced with a reason. |
| What holds it back | Date labels on the chart will run together late in the season, so the script will need a small fix by week 38. | Chart date labels will run together late in the season, from about week 38, because the script never thins or rotates them. | Date labels on the chart will start to collide from about week 38, so the script needs a small fix later in the season. |
| Why this grade | The script reran cleanly and reproduced the workbook exactly. Numbers follow the written rules, agree with July's issued table, and every correction is explained. Most professionals would miss a data trap or document less. | The script ran cleanly, reproduced the July figures and caught the mislabeled, duplicate and superseded records. Site treatment levels are right and explained, and the chart is slide-ready. The only known flaw is crowded chart labels weeks from now. | The script runs cleanly, catches the mislabeled records, matches the issued table and shows which sites need treatment and why. The chart is slide-ready. Most professionals would deliver fewer checks and thinner notes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The script reproduces the workbook, matches July's issued figures, and site levels follow the rules. The two weaknesses need rare typing errors; one triggers a named warning, the other stops the run, so neither passes silently.
- **Nothing** (the middle answer). The script reran cleanly, gave the same week 32 results and matches July's issued table. The two faults need rare future typing errors: one triggers a warning naming the collection, the other stops before writing anything.
- **Nothing**. The script reproduces the workbook exactly, July's figures match, and site levels follow the rules. The two script faults need rare typing errors; one still prints a warning, the other stops without producing wrong results.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **60 minutes**
  - Make the script stop and name any lab or bench record dated after the report week unless the full trap log contains that collection, then retest and confirm week 32 is unchanged. (25 minutes)
  - Let a correction line point to one bench row by tab and row number, update the instructions, stop message and corrections file to match, and test with a duplicated ID. (35 minutes)
- **60 minutes** (counts)
  - Make the script skip a later-dated lab or bench record only when the trap log lists that later collection; otherwise stop and name it. Retest with a mistyped date. (25 minutes)
  - Add an optional column to the corrections list that picks one bench row by tab and row number, update the instructions and stop message, and test a duplicated ID. (35 minutes)
- **70 minutes**
  - Make the script check lab results dated after the report week against the full trap log, stop and name any without a match, then retest with mistyped dates. (30 minutes)
  - Add an optional tab-and-row column to the corrections list so one line changes one bench row, update the instructions and stop message, and test it. (40 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The message says the script stops and names any record that doesn't join. A lab result mistyped with a date after the report week is instead dropped and results are written; in a test, a lost positive lowered a site from level 3 to 2. *(does not work)*
2. If a bench row is typed with another collection's ID, the script stops and says to add a correction line. No line can fix it, because corrections change both rows sharing that ID. Corrections need a way to pick one row. *(does not work)*

The verdict: The week 21 to 32 workbook, chart and site levels are correct and match the issued July table. The weekly script has two gaps: it can drop a mistyped lab result without naming it, and one kind of bench typo cannot be corrected as instructed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Season numbers are right, match the July table, and come with a clear, honest site-by-site treatment summary ready for the client meeting. | Every week 32 figure and site level follows the SOP, matches the July table, and each data fix is logged with its reason. | Every week 32 figure and site level follows the SOP, matches the issued July table, and can be traced through the data notes. |
| What holds it back | Some mistyped IDs in future weeks would be dropped with only a warning, or could not be fixed through the corrections list as promised. | A lab ID mistyped with a future date is silently dropped, although the message promises that any record that doesn't join stops the script. | A lab record mistyped with a later date is dropped with only a warning, though the message promises the script will stop. |
| Why this grade | The script runs, every requested piece is there, and this season's results follow the written rules. The faults affect only rare future typing errors, and the script's count check should warn about a dropped result. | The script runs cleanly, the numbers are right, and the message tells Deborah which sites need treatment and why. The two faults need unusual future typing errors and don't affect this week's results. | The numbers, site treatment levels and chart are right and ready for Tuesday, and the script reruns cleanly. The faults affect rare future typos, and the script still prints a warning for the dropped lab result. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed weeks 21-32 independently (latest sync, OK traps only, final lab versions, own MLE and profile-likelihood solver): every Weekly index figure agrees, including week 32 VI 0.4275, week 30 VI 0.554 and week 31 VI 0.483.
- Compared weeks 21-26 with the issued interim table: all values agree at the issued rounding.
- Recomputed week 32 site status from the 17 positive pools and the gravid counts: all ten levels, densities and the River Terrace asterisk are correct.
- Checked the corrections (HCL/HLC and the Oxon Meadow 0716/0717 labels), the 5 duplicate syncs, 4 superseded results, 2 pools left out and 15 invalid collections against the raw files: all correct.
- Checked the message's claims (0.093 from the one SAL pool, Watch without it, Holly Lane still level 2 if the cracked pool were positive, 2.4 times the mean): all hold.
- Re-ran the script on the supplied inputs: workbook contents and chart are identical to those handed in.
- Viewed the chart: values, threshold lines, labels and five-year mean are correct and legible.
- Ran a mock week 33, a re-run of week 31, and a run with all week 32 lab pools removed: all finish, with warnings where expected.
- Altered one lab CollectionID to a date after the report week: the script did not stop, dropped a POSITIVE pool and lowered a site's level.
- Altered a lab ID to an earlier wrong date, and bench and trap-log IDs to a later wrong date: the script stopped as promised.
- Mis-keyed one bench ID so it duplicated another, then added the correction line the script asks for: the script still stopped.

Inspector 2:

- Rebuilt weeks 21-32 independently from the raw exports: densities, MIR, MLE, 95% limits and vector index all match the Weekly index tab.
- Compared weeks 21-26 with the issued interim table: all values agree at the issued rounding.
- Rebuilt week 32 site status: all ten densities, positive-pool counts and levels match, including River Terrace as 2\* with no data.
- Checked the Abundance (396 rows), Collections (312), Counts (1,448) and Pools (564) tabs against my own cleaned data: no differences.
- Checked the Data notes: 5 corrections, 5 duplicate syncs, 4 superseded results, 2 pools left out and 15 invalid collections are all right.
- Checked the corrections list against the trap log notes, bench sheet and lab pool numbers: all five lines are justified.
- Checked the figures in the message (0.428, 2.4 times, 0.554, 0.483, 0.093 from the SAL pool, 67 at Holly Lane, the cracked-tube pool of 21): all correct.
- Viewed the chart: plotted values, labels, action lines and title are correct and readable.
- Ran the script as delivered: it reproduces the submitted workbook cell for cell.
- Ran the script for weeks 21 and 26, a mock week 33, and a week with no SAL pools: all worked, and the footnote appears.
- Ran the script with an empty corrections list: it stops, names the 12 problems and writes nothing.
- Changed a lab CollectionID to a date after the report week (FDSG0813 to FDSG0831): the script did not stop and wrote wrong results.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Clean record counts: the 317 trap log rows become 312 collections once 5 repeat syncs are dropped (latest kept, which turns HLC-L-0714 to FAN and LRG-G-0804 to BATT); 297 are status OK, giving 302 valid trap-nights (GRV 117, LT 115, BGS 70). 297 have a bench row; 10 valid collections are true zeros.
   - The work **agrees**
2. Corrections needed for the joins: bench HCL-B-0804 is HLC-B-0804; bench and lab OXM-G-0716 and OXM-L-0716 are OXM-G-0717 and OXM-L-0717 (late storm pickup, per trap log note; 6 lab pools affected). No unmatched records remain.
   - The work **agrees**
3. Final pool results: 568 lab rows become 564 pools after 4 repeats replace version 1; 17 POSITIVE, 545 Negative, 1 Inconclusive (26-0448) and 1 Not tested (26-0450), the last two left out of rates. Pool 26-0404 becomes POSITIVE on repeat; positive pool 26-0460 from a failed trap (LRG-G-0804) counts.
   - The work **agrees**
4. Weeks 21-26 reproduce the issued interim table, e.g. week 26: 292 CPR over 10 gravid nights = 29.2, 2 positive of 32 pools, MIR 5.83, MLE 6.46 (1.07 to 19.89), vector index 0.189.
   - The work **agrees**
5. Week 32 (Aug 9-15): CPR 493 females over 9 gravid nights = 54.8; 3 of 41 CPR pools positive, 562 tested, MIR 5.34, MLE 6.10 (95% 1.52 to 15.83). SAL 26 over 10 light nights = 2.6; 1 of 11 pools positive, 31 tested, MIR 32.26, MLE 35.90 (2.08 to 149.97).
   - The work **agrees**
6. Vector index by week: 21-25 0.000; 26 0.189; 27 0.000; 28 0.000; 29 0.097; 30 0.554; 31 0.483; 32 0.428. Week 30 is Response, 31 and 32 are Watch, all others Routine. Week 32 five-year mean is 0.176, so this season is about 2.4 times the mean.
   - The work **agrees**
7. CPR MLE per 1,000 for weeks 27-31: 0.00, 0.00, 2.61, 11.09, 14.17; CPR per gravid night: 34.5, 32.0, 37.1, 50.0, 34.1.
   - The work **agrees**
8. Week 32 site status (CPR per gravid night; positive pools in weeks 31-32; level): FDS 83.0, 2, level 3; KLF 72.0, 2, level 3; HLC 67.0, 0, level 2 on density; LRG 37.0, 1, level 2; MCC 76.0, 1, level 2; PBH 96.0, 1, level 2; STV 41.0, 1, level 2; RTM no data, 1 (SAL), level 2\*; OXM 16.0, 0, level 1; SDB 5.0, 0, level 1.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
