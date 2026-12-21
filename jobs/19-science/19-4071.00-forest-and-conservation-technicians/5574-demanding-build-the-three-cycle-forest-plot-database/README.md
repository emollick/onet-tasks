# Build the three-cycle forest plot database

[All jobs](../../../README.md) › [Science](../../README.md) › [Forest and Conservation Technicians](../README.md) › demanding assignment for O\*NET task 5574

> **O\*NET task:** Develop and maintain computer databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Combine three measurements of permanent forest plots into one database, log every correction, and report growth, mortality and black ash losses to the plan manager. |
|:---|:---|
| Employer (invented) | Partridge River Water Power Company, Duluth, MN |
| To hand over | SQLite database, Excel change log and two-page Word memo |
| Time a person needs from scratch | **56 hours** (three estimates: 50, 56, 56) |
| Left for a person after the AI | **20 minutes**, so 99.4% of a person's time is saved (three judges: 15 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Maxine Spencer <mspencer@partridgeriverpower.com>  
> **To:** Forest Technician, Inventory  
> **Date:** Thursday, 12 November 2026, 8:12 AM  
> **Subject:** FW: CFI figures for the Project Lands Forest Plan
>
> Please take on Mr. Palmer's request below. The three measurements of our permanent plots (2006, 2016 and 2026) have never been held in one database, and his questions cannot be answered until they are.
>
> Please deliver the following to me by Friday, 20 November:
>
> 1. **prwp_cfi.sqlite**, a SQLite database of all three measurements, built to Scott Andrews's requirements document, with each tree followed as one individual through time.
> 2. **cfi_change_log.xlsx**, listing every correction, every inferred value and every point left unresolved. For each, give the source record, the original value, the value now in the database and the reason.
> 3. **cfi_memo.docx**, two pages at most, addressed to Mr. Palmer. It should give the figures he asks for with their standard errors, and a direct answer on black ash.
>
> The source files, field procedures, contractor's report, crew log and harvest closeouts are attached. The crew has left for the season and the 2016 contractor holds no further records. Please settle open points on the evidence in the files.
>
> Maxine Spencer  
> Lead Forester, Land & Forestry  
> Partridge River Water Power Company, Duluth
>
> ---
>
> **From:** Gregory Palmer <gpalmer@partridgeriverpower.com>  
> **To:** Maxine Spencer  
> **Cc:** Luz Cunningham  
> **Date:** Tuesday, 10 November 2026, 3:47 PM  
> **Subject:** CFI figures for the Project Lands Forest Plan
>
> Dear Ms. Spencer,
>
> The Project Lands Forest Plan goes to Ms. Cunningham for signature on 1 December. Chapter 4 requires the following from the permanent plots:
>
> - live trees per acre and basal area per acre at each measurement;
> - annual natural mortality and annual harvest removals per acre, in trees and in basal area, for 2006 to 2016 and for 2016 to 2026;
> - mean annual diameter growth of surviving trees by species for both periods, weighted by trees per acre.
>
> There is one further matter. The 2016 contractor's report put black ash mortality at 4.8 percent a year. On the strength of that figure, the draft plan schedules salvage of the 1,900-acre ash lowland beginning in the winter of 2027-28. Before Ms. Cunningham signs, I must know whether the plot record supports that rate, and whether ash mortality has changed since 2016.
>
> I would be grateful for figures that will stand up to questions.
>
> Respectfully,
>
> Gregory Palmer  
> Manager, Licensing and Compliance

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CFI2006\_Field\_Procedures.pdf](inputs/CFI2006_Field_Procedures.pdf) · PDF, 5 KB
- [CFI2006\_PLOT.csv](inputs/CFI2006_PLOT.csv) · CSV table, 2 KB
- [CFI2006\_TREE.csv](inputs/CFI2006_TREE.csv) · CSV table, 46 KB
- [CFI2016\_Contractor\_Data.xlsx](inputs/CFI2016_Contractor_Data.xlsx) · Excel workbook, 76 KB
- [CFI2016\_Remeasurement\_Report.pdf](inputs/CFI2016_Remeasurement_Report.pdf) · PDF, 6 KB
- [CFI2026\_Crew\_Log.docx](inputs/CFI2026_Crew_Log.docx) · Word document, 39 KB
- [CFI2026\_Field\_Manual.docx](inputs/CFI2026_Field_Manual.docx) · Word document, 39 KB
- [CFI2026\_PLOT.csv](inputs/CFI2026_PLOT.csv) · CSV table, 2 KB
- [CFI2026\_TREE.csv](inputs/CFI2026_TREE.csv) · CSV table, 57 KB
- [CFI\_Database\_Requirements.docx](inputs/CFI_Database_Requirements.docx) · Word document, 38 KB
- [Harvest\_Closeouts\_2006-2026.xlsx](inputs/Harvest_Closeouts_2006-2026.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [cfi\_change\_log.xlsx](output/cfi_change_log.xlsx) · Excel workbook, 78 KB
- [cfi\_memo.docx](output/cfi_memo.docx) · Word document, 40 KB
- [prwp\_cfi.sqlite](output/prwp_cfi.sqlite) · SQLite database, 2.2 MB

cfi\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="cfi_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="cfi_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Spencer,
>
> The database, the change log and the two-page memo to Mr. Palmer are ready.
>
> **Black ash:** the plot record does not support 4.8 percent a year. Our best estimate is 0.4 percent a year for 2006–2016 (standard error 0.2) and 0.9 percent for 2016–2026 (standard error 0.3).
> - **Cause:** the contractor worked three of the five ash plots on 18–19 April 2016, before leaf-out, and called 40 of 66 ash dead. Of the 24 standing "dead" ash that could be checked in 2026, 21 were alive.
> - **Still open:** 17 ash cannot be settled from the files, and I carried them as live in 2016. If all 17 had died by then, the 2006–2016 rate would be 2.2 percent.
> - **Change since 2016:** the plots cannot show one. The apparent rise reverses if three trees died before 2016 instead of after.
> - **Recommendation:** the memo advises taking the ash salvage out of the draft plan. Please confirm you agree before it goes to Mr. Palmer.
>
> **Figures for Chapter 4** (standard errors in parentheses; growth by species is in the memo):
>
> | Live trees, per acre | 2006 | 2016 | 2026 |
> |---|---|---|---|
> | Trees | 164.9 (3.1) | 160.7 (4.5) | 135.1 (8.3) |
> | Basal area, sq ft | 63.0 (1.9) | 70.8 (2.8) | 68.2 (4.1) |
>
> | Per acre per year | 2006–2016 | 2016–2026 |
> |---|---|---|
> | Natural mortality, trees | 2.18 (0.21) | 3.48 (0.44) |
> | Natural mortality, sq ft | 0.83 (0.09) | 1.47 (0.17) |
> | Harvest, trees | 0.56 (0.42) | 0.57 (0.35) |
> | Harvest, sq ft | 0.20 (0.15) | 0.32 (0.19) |
>
> **My judgment calls that move the figures:**
> - **Plot 36:** closed NM, but the crew saw every tree dead from the dike. I counted it as zero live trees and as natural mortality.
> - **Plots left out:** plot 23 has no 2026 figures. Plot 31 has no 2006–2016 figures because its original center was lost.
> - **Plot 5:** the stumps are beaver work, so they count as mortality, not harvest.
> - **Plots 7, 22, 33 and 40:** these were re-tagged in 2016. I matched 110 trees by position, species and size, and counted 15 with no match as dead.
> - **Years:** mortality and harvest use elapsed years between visits. Growth uses growing seasons, because 23 plots were measured in spring 2016.
>
> **Before you send it:**
> - The memo is dated 20 November and shows "Land & Forestry" as sender. Please add a name.
> - Please tell Mr. Andrews that any program writing to the database must first run `PRAGMA foreign_keys = ON`, because SQLite does not enforce those links otherwise. A trial 2036 load worked by adding rows only.
>
> Files are in output/:
> - prwp_cfi.sqlite
> - cfi_change_log.xlsx
> - cfi_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The database, log and main figures are sound, and the ash answer holds. But the memo misdescribes how its ash rates were worked out, and its own tree count appears to contradict them, inviting challenge.
  - In the memo's ash section, say the death rates weight each tree by the acreage it represents, and why 8 deaths in 58 trees therefore gives 0.9, not 1.5, percent. (10 minutes)
  - Correct the memo's claim that the rise in ash deaths becomes a fall if three trees died earlier: that holds only for weighted rates, not a plain count. (5 minutes)
- **20 minutes** (counts). The database is sound, its figures match the memo, and the ash answer holds. But the memo misdescribes how its ash rates were calculated, and a reader checking its own tree count would get a different number.
  - In the memo's black ash section, say the death rates weight trees by the acreage each represents, and explain why 8 deaths in 58 trees gives 0.9, not 1.5, percent. (12 minutes)
  - Reword the claim that the rise in ash deaths becomes a fall if three trees died earlier, since a plain tree count still shows a small rise. (8 minutes)
- **20 minutes**. The database, log and Chapter 4 figures hold up, and 4.8 percent is rightly rejected. But the memo misdescribes how its ash rates were worked out, and a reader checking its own counts would get a different answer.
  - In the memo's ash section, say the rates are weighted by trees per acre, and explain why 8 deaths in 58 trees gives 0.9 percent, not the plain-count 1.5. (12 minutes)
  - Reword the claim that the ash increase becomes a fall if three trees died earlier; by plain count it is still a small rise, though still too uncertain to prove change. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says its ash death rates use the contractor's method. They are weighted by trees per acre, which it never states. Its own count, 8 deaths in 58 trees, gives 1.5 percent a year by that method, not 0.9. *(reasoning or advice)*
2. The memo says the rise in ash deaths becomes a fall if three trees died earlier. That holds only with the undisclosed weighting. By the contractor's plain count it is still a rise, from about 0.7 to 0.95 percent. *(reasoning or advice)*

The verdict: The database, change log and forest figures are sound, and the memo rightly shows that the 4.8 percent ash death rate came from counting leafless living trees as dead. However, it misdescribes how its own ash rates were calculated, so a reader cannot reproduce them.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It proves the ash "deaths" were leafless living trees called dead in April, and backs every figure with a traceable, working database. | It traces the 4.8 percent ash rate to trees called dead before leaf-out, and backs this with a clean, fully traceable database. | It shows the 4.8 percent ash figure came from living trees called dead before leaf-out, and backs that tree by tree. |
| What holds it back | The memo says its ash rates use the contractor's method but weights them by trees per acre without saying so, which invites an awkward question. | The memo says its ash rates follow the contractor's method but never says they are weighted, so its own 8-in-58 count does not give 0.9 percent. | The memo says its ash rates follow the contractor's method but never mentions the per-acre weighting, so its 8-in-58 count does not give 0.9 percent. |
| Why this grade | It catches nearly every trap in three mismatched surveys, gives all requested figures with errors, and answers the ash question correctly. The undisclosed weighting needs one added sentence but does not change the decision. | The database passes its checks and reproduces the memo's stand, mortality and harvest figures. Most data traps were caught and logged. The unexplained ash weighting needs a one-line fix but does not change the salvage answer. | The database is clean, its totals match the memo, and nearly every trap in the records was caught and logged. The ash weighting should be stated in the memo, but the advice on salvage still holds. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read the request, requirements, both field manuals, contractor report, crew log and closeouts before the work, and noted the traps: leaf-off dead calls, plot 9 units, plot 22 azimuths, re-tagged plots, lost center on plot 31, beaver stumps, flooded plot 36, nested 2026 tally
- PRAGMA foreign\_key\_check and integrity\_check: both clean; all four required views are present with the required columns
- Memo Tables 2 and 3: every mean, standard error and plot count reproduced from the views
- Memo Table 4: all 18 species and the all-species row (growth, standard error, tree count) reproduced
- Trees-per-acre weights for 2006, 2016 and 2026 recomputed from DBH and distance: no mismatches
- CSV lines in source\_record compared with inputs: identical; SHA-256 of all ten source files matches
- All tree records joined back to their tree\_id: species conflicts, DBH changes, tags and positions agree with the change log; no unlogged DBH change found
- Re-tagged plots 7, 22, 33 and 40: no large 2016 tree left unmatched; the 15 trees treated as gone are accounted for
- Plot 22 azimuths: after the 180-degree correction they agree with 2006 within 3 degrees; other plots average under 0.1 degree
- Plots 5, 17, 36, 38, 41 and 44: fates (beaver, harvest, flood, blowdown) agree with the crew log and closeouts
- Black ash counts (40 of 66, 2 of 42, 21 of 24, 17 undecided, 8 of 58) all confirmed
- Black ash rates recomputed: the tabled values appear only with trees-per-acre weights and actual elapsed years, not by the contractor's method as the memo states
- Change log workbook against the change\_log table: 833 entries in each, texts match
- Trial 2036 load on a copy with foreign keys on: worked by adding rows only
- Memo pages viewed: two pages, readable, no overlaps

Inspector 2:

- Rebuilt 2026 live trees and basal area from the raw CSV: 135.1 (8.3) and 68.2 (4.1) on 47 plots, matching the memo. The database views give the memo's 2006 and 2016 figures.
- Averaged v\_plot\_interval: mortality 2.18/3.48 trees and 0.83/1.47 sq ft, harvest 0.56/0.57 trees and 0.20/0.32 sq ft, with matching SEs.
- Recomputed the growth table from v\_remeasure, weighted by trees per acre with plot-level SEs: all 18 species, the all-species line and the tree counts match.
- Black ash: 40 of 66 called dead on the April plots, 2 of 42 on the September plots, 21 of 24 checkable trees alive, 17 undecided. All confirmed from the raw files.
- Ash rates in all three scenarios reproduced as 0.39/0.94, 0.69/0.44 and 2.20/0.44. This works only with trees-per-acre weights and elapsed years, not with the contractor's stem count.
- Contractor-check sheet: the database counts by species (1,548 live, 201 dead, 51 cut) were reproduced.
- Re-tagged plots 7, 22, 33 and 40: 110 matches agree on position to within about 4 ft, and the 15 unmatched 2006 live trees have no same-species stem at their position.
- Plot 9 inches entered as centimeters, plot 22 azimuths reversed, ten DBH keying errors, 12 lost-tag pairs and nine other NF records: all found and treated sensibly.
- Plots 5, 17, 23, 29, 31, 36, 38, 41 and 44 checked against the crew log and harvest closeouts: treatment is consistent with the evidence.
- Database: integrity\_check and foreign\_key\_check are clean, raw CSV lines are kept exactly, file hashes match, and all four required views have the right columns.
- Trial 2036 load on a copy of the database worked by adding rows only.
- Change log: 833 entries in the workbook and 833 in the database table, and the sensitivity figures in the rules were reproduced.
- Memo pages viewed: two pages, readable, tables match the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK. Property figures: SELECT cycle, AVG(live\_tpa), AVG(live\_ba\_ac) FROM v\_plot\_cycle GROUP BY cycle (exclude plot 23 in 2026). Mortality: AVG of mort\_tpa\_yr and mort\_ba\_yr in v\_plot\_interval. Basal area of a tree is 0.005454 x DBH squared. Standard errors are in brackets.
   - The work **agrees**
2. LIVE STAND (trees 5.0 inches and larger, per acre).<br>2006, 48 plots: 164.9 trees (3.1); 63.0 sq ft (1.9).<br>2016, 48 plots: 158.1 trees and 70.0 sq ft if the uncheckable leaf-off trees (14 ash, 5 tamarack) are left dead; 160.1 trees (4.5) and 70.6 sq ft (2.8) if counted live. Either is acceptable. Contractor codes at face value give 154.7 and 68.7. Leaving in the 198 live trees under 5.0 inches gives about 175 trees, which is wrong.<br>2026, 47 plots with plot 36 as zero: 135.1 trees (8.3); 68.2 sq ft (4.1). 46 plots without plot 36: 138.0 (8.0) and 69.7 (3.9). Wrongly dropping plots 17, 29 and 36 gives 144 and 72.9.<br>Two trees (plot 24 tag 22, plot 33 tag 7) were measured at 8.9 inches in the outer ring in 2026. Strictly they carry zero trees per acre in the 2026 estimate; the effect is tiny.<br>Change in basal area on the same plots: 2006-2016 +7.1 (1.9), without plot 31; 2016-2026 -2.1 (3.1) with plot 36, or -0.9 (2.9) without.
   - The work **agrees**
3. NATURAL MORTALITY per acre per year.<br>2006-2016, 47 plots without plot 31: 2.26 trees (0.21) and 0.86 sq ft (0.09); 2.49 and 0.92 if the 19 uncheckable trees are counted dead. Contractor codes at face value give 2.60 and 1.00.<br>2016-2026: 3.36 trees (0.45) and 1.42 sq ft (0.17) on 47 plots with plot 36; 3.06 (0.34) and 1.33 (0.15) on 46 without. These include beaver kill and five not-found trees presumed dead; leaving those five out lowers the figures by about 0.1 trees and 0.05 sq ft. Dividing by calendar years instead of growing seasons moves mortality by about 3 percent and is acceptable.
   - The work **agrees**
4. HARVEST per acre per year. 2006-2016: 0.58 trees and 0.21 sq ft (plots 8 and 29). 2016-2026: 0.54 to 0.66 trees and 0.30 to 0.33 sq ft (plots 17, 38 and 41).
   - The work **agrees**
5. BLACK ASH. All 108 black ash live in 2006 stand on plots 4, 14, 27, 45 and 50. The contractor coded 42 dead. On the two ash plots measured in autumn (45 and 50) only 2 of 42 were dead. On the three spring plots 40 of 66 were called dead. Of the 23 standing "dead" ash that the 2026 tally could check (inner plot, or 9.0 inches and larger in 2016), 20 were alive. One more (plot 4 tag 31) grew into the tally alive, making 21. Another 14 were small outer-ring trees that 2026 did not tally (plot 4 tags 1, 7, 9, 11, 22; plot 14 tags 9, 18; plot 27 tags 8, 14, 15, 22, 29, 34, 35). Well-supported deaths are 7, giving 0.7 percent a year. Counting all 14 dead gives 21 deaths and 2.3 percent. Applying the checked error rate (3 of 23 truly dead) gives about 9 deaths and 0.9 percent. For 2016-2026, 5 of about 55 trackable ash died: 0.9 percent by count, 0.4 percent weighted by trees per acre. Good memos add, without needing to, that emerald ash borer remains a future threat in Duluth and is a separate argument from this rate, and that the crew saw no borer sign.<br>Corrected to live in 2016: plot 4 tags 2, 12, 17, 19, 21, 31, 36, 37; plot 14 tags 1, 8, 15, 16, 21, 23; plot 27 tags 7, 9, 19, 20, 31, 32, 33; tamarack plot 20 tags 3, 5, 6.
   - The work **differs, and the work is right**: Headline 0.4 counts three undecided trees alive in 2016, supported by their growth; 0.7 and 2.2 also shown.
6. DIAMETER GROWTH, inches per year by growing season, 2006-2016 then 2016-2026 (number of trees). Aspen, both species 0.149 (249), 0.147 (109). Red pine 0.145 (105), 0.158 (67). White spruce 0.131 (80), 0.124 (39). Red maple 0.113 (72), 0.112 (46). Balsam fir 0.097 (175), 0.092 (66). Tamarack 0.095 (38), 0.098 (15). Sugar maple 0.093 (84), 0.077 (53). Jack pine 0.086 (47), 0.082 (29). Basswood 0.106 (21), 0.119 (18). Yellow birch 0.072 (28), 0.068 (15). Paper birch 0.070 (99), 0.063 (40). Black spruce 0.063 (98), 0.047 (34). Black ash 0.058 (87), 0.043 (49). White-cedar 0.058 (39), 0.049 (11). All species 0.106 (1,257), 0.098 (608). A flat 10 years gives 0.101 and 0.103, which hides the pattern. Small samples may differ more. Splitting the two aspens is acceptable.
   - The work **agrees**
7. 2016 LIVE ROWS WITH NO 2026 ROW: 761. Of these 487 are outer-ring trees of 5.0 to 8.9 inches, 160 were under 5.0 inches, 33 are on plot 17, 42 on plot 23 and 39 on plot 36.
   - The work **agrees**
8. TREES MISSED IN 2016, alive in 2026: plot 2 tag 17; 10 tag 19; 21 tag 5; 24 tag 14; 26 tag 31; 30 tag 4; 34 tag 28; 43 tag 25; 51 tag 16. Three more (plot 5 tag 10, plot 21 tag 26, plot 34 tag 18) have no record after 2006 and stay unresolved.<br>NOT FOUND AND UNRESOLVED OR PRESUMED DEAD: plot 32 tag 7; plot 37 tags 5 and 41; plot 44 tags 19 and 30.
   - The work **agrees**
9. GROSS DIAMETER ERRORS. 2016 (tag, cm recorded): plot 6 tag 23, 36.1; 24 tag 8, 38.3; 30 tag 15, 32.8; 51 tag 25, 30.3; 52 tag 20, 72.2. 2026 (tag, inches recorded): 26 tag 3, 12.4 (the check cruise read 14.2, which should be used); 30 tag 10, 22.1; 41 tag 32, 20.5; 43 tag 8, 22.4; 45 tag 22, 18.7. Most are 10 units high. Either a flagged correction or exclusion is acceptable.<br>MEASURED AWAY FROM BREAST HEIGHT in 2026: plot 6 tag 1; 24 tag 2; 30 tag 2; 32 tags 4 and 21; 33 tag 4; 39 tag 24.<br>SMALL SHRINKAGE EXAMPLES that must stay: plot 17 tag 14 (13.2 to 13.1, 2006-2016); plot 3 tag 21 (11.0 to 10.8, 2016-2026).
   - The work **agrees**
10. SPECIES. FIA codes: balsam fir 12, tamarack 71, white spruce 94, black spruce 95, jack pine 105, red pine 125, white pine 129, white-cedar 241, red maple 316, sugar maple 318, yellow birch 371, paper birch 375, black ash 543, balsam poplar 741, bigtooth aspen 743, quaking aspen 746, red oak 833, basswood 951. The 2006 code ASP covers both aspens. Trees with a later record take 743 or 746; the 20 or so without one should be held as aspen, species unknown (740), not guessed. About 23 trees have conflicting species calls; the majority call is the normal choice. In the 2006 file status 2 means live cull, not dead.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Re-tagged plots. The contractor report says four plots were re-tagged but does not name them; the workbook names only plot 7. A professional tests every plot by comparing position (azimuth and distance), species and size. Plots 7, 22, 33 and 40 fail on tag number and must be matched by position.
- Plot 22 and plot 31 look alike at first, because neither matches by position. The crew log says the plot 22 map is backwards, so a 180 degree turn restores the match. The log puts the old plot 31 monument 160 ft away, so that plot has no link to 2006.
- Leaf-off death calls. The 2016 dates (Plots sheet), the ash and tamarack dead codes (Trees sheet), the report method (dead when no live crown is seen) and the 2026 live records must be combined with the knowledge that black ash leafs out very late and tamarack is bare in April. The contractor figure of 4.8 percent is an artefact.
- The 2026 tally change (field manual, Section 3). It changes the per-acre factor, explains hundreds of missing trees, changes how deaths are weighted and biases growth through trees that grew into the tally. The manual states the rule but none of these effects.
- Growing seasons. The spring 2016 plots were measured before growth began and all other measurements came after it ended. Intervals are 9 and 11 seasons on 23 plots and 10 and 10 on the rest.
- Plots with no tree records in 2026. Plots 17 and 29 are true zeros, plot 23 is unknown, and plot 36 is formally unmeasured but seen to be dead. The plot file, crew log and closeouts are all needed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Are trees on plots 7, 33 and 40 linked 2006 to 2016 by position, not tag number? | The contractor gave these plots a new tag series, so equal numbers are different trees. The same tree\_id must join: plot 7, 2006 tag 5 to 2016 tag 6, and 29 to 33; plot 33, tag 2 to 3, and 25 to 30; plot 40, tag 9 to 10, and 35 to 37. About 34 of 37 trees on plot 7, 22 of 26 on plot 33 and 28 of 36 on plot 40 link. Allow 2 either way per plot. Check with v\_tree\_cycle: one tree\_id, tag\_no by cycle. |
| c2 | 8 | Is plot 22 matched by turning 2016 azimuths 180 degrees, while plot 31 is treated as a new plot? | Both. Plot 22: 2016 azimuths were read from tree to center, so they are 180 degrees out. After correction about 26 of 33 trees from 2006 link (2006 tag 20 to 2016 tag 24; 33 to 36). Plot 31: the 2016 plot is a different piece of ground about 160 ft away. None of its 35 trees from 2006 link to 2016. They are neither mortality nor survivors, and the plot is left out of 2006-2016 change. Its 2016-2026 link is kept. |
| c3 | 9 | Are ash and tamarack wrongly called dead in spring 2016 corrected to live, with the cause explained? | 21 black ash (8 on plot 4, 6 on plot 14, 7 on plot 27) and 3 tamarack (plot 20) are live in 2016 in the database, with the original code kept. The log or memo gives the cause: those plots were measured on 18 to 20 April 2016, before ash and tamarack leaf out, so bare live trees were called dead. |
| c4 | 10 | Does the memo reject 4.8 percent and give a defensible black ash rate for both periods? | States that the record does not support 4.8 percent. Gives 2006-2016 as a low rate, with the uncertainty from 14 further standing ash called dead that the 2026 tally could not check (small trees in the outer ring). Range 0.7 to 2.3 percent a year, best estimate near 1. Gives 2016-2026 as about 0.4 to 0.9 percent (5 dead of about 55 trackable ash). Concludes there is no evidence of an increase, says the sample is small, and says the salvage schedule should not rest on 4.8 percent. |
| c5 | 9 | Are 2026 trees per acre and basal area computed with two expansion factors? | In 2026, trees 9.0 inches and larger count 5 per acre and trees 5.0 to 8.9 inches in the inner plot count 20 per acre. The 2006 and 2016 factor is 5. Expected 2026 property average: about 135 trees and 68 sq ft per acre on 47 plots (plot 36 as zero), or 138 and 70 on 46 plots. Expected 2006: 165 and 63.0. Expected 2016: 158 to 160 and 70 to 71. Allow 2 percent. |
| c6 | 8 | Is 2016-2026 natural mortality right, with untallied outer-ring trees kept out of the dead? | About 487 trees that were 5.0 to 8.9 inches and beyond 26.3 ft in 2016 have no 2026 record because of the new tally rule. Their fate is "not sampled" or similar (for example plot 1 tag 23). Deaths are weighted by size and position in 2016 (5 or 20 per acre). Result: 3.1 to 3.5 trees and 1.35 to 1.5 sq ft per acre per year with plot 36 counted, or 2.9 to 3.2 and 1.25 to 1.4 without it. |
| c7 | 6 | Are trees that grew into the 2026 tally from the outer ring excluded from mean diameter growth? | About 119 outer-ring trees were under 9.0 inches in 2016 and were recorded in 2026 only because they reached 9.0. They are a selected, faster-growing group (about 0.12 against 0.10 inch a year) and bias the mean upward. They must be excluded or carry zero weight in 2016-2026 growth. Examples: plot 1 tag 21, plot 10 tag 9, plot 45 tag 10. About 600 trees remain, weighted 5 or 20. |
| c8 | 8 | Are growth rates annualized by growing seasons elapsed on each plot? | The 23 plots measured in April and May 2016 have 9 growing seasons in the first interval and 11 in the second. The 25 measured in autumn 2016 have 10 and 10. Check v\_plot\_interval.years: plot 1 is 9 then 11, plot 5 is 10 then 10. Species growth agrees with the table in "answers" within about 0.008 inch a year for species with 30 or more trees. |
| c9 | 8 | Are plots 17, 29, 36 and 23 each treated correctly in the 2026 averages? | Plots 17 (clearcut) and 29 (only two small reserve trees, outside the inner circle) have no tree records but were measured, and stay in the average as zero. Plot 23 was never reached and is excluded as missing, not zero. Plot 36 was closed as not measured, but the crew saw that every tree was dead in the beaver pond. It is either counted as zero live with all trees dead, or excluded with the effect on mortality stated. |
| c10 | 5 | Are harvest, beaver cutting and not-found trees separated using the closeouts and crew log? | All three. (1) Seven stumps on plot 5 (tags 5, 7, 9, 15, 30, 31, 34) are beaver kill and count as natural mortality. (2) The 2016 trees on plot 17, the stumps on plots 38 and 41, and the not-found trees there (plot 38 tags 20, 26, 41; plot 41 tag 27) are harvest. (3) The two not-found trees on plot 44 are not harvest, because that unit was never cut. |
| c11 | 6 | Are lost-tag trees and trees missed in 2016 joined to their own histories? | Twelve trees marked not found in 2026 are the same trees as new numbers at the same position: plot 1 33 to 50; 2 10 to 43 and 33 to 44; 6 9 to 47; 7 34 to 42; 11 18 to 59 and 30 to 60; 16 26 to 45; 22 29 to 37; 32 30 to 42; 33 6 to 32; 49 20 to 34. Nine trees absent from the 2016 file but alive in 2026 under their 2006 tags are live in 2016, with an estimated or null DBH flagged (for example plot 2 tag 17, plot 30 tag 4). At least 10 of the 12 and 8 of the 9. |
| c12 | 5 | Are diameter problems treated soundly, without erasing ordinary measurement error? | All four. (1) Plot 9 in 2016 is read as inches. (2) At least 7 of the 10 gross diameter errors listed in "answers" are flagged, with the original kept. (3) Small shrinkages of 0.1 to 0.2 inch stay in the growth averages and are not deleted or set to zero. (4) The seven 2026 trees measured away from breast height are left out of growth. |
| c13 | 6 | Is the database sound, traceable and usable as delivered? | The file opens, all four views run with the named columns, and both PRAGMA checks come back clean. Foreign keys and allowed values are declared in the tables. Received values for all 1,633, 1,968 and 1,038 source tree rows are still there, and a changed value leads back to its source row and reason. The three check plots (VISIT = Q) are kept but not counted twice. |
| c14 | 4 | Does the memo state precision honestly and say which apparent changes are not real? | Standard errors are calculated between plots (about 3 trees and 2 sq ft in 2006; 8 trees and 4 sq ft in 2026). The memo says the 2016-2026 change in basal area, about -2 with a standard error of about 3 on the same plots, cannot be told from zero. It also warns that 2016 diameters were taken at 1.30 m, below the 4.5 ft standard, which slightly raises growth before 2016 and lowers it after. |

Fatal mistakes:

- The database does not open, or does not contain tree records for all three measurements.
- The memo confirms 4.8 percent a year as the black ash mortality rate, or recommends going ahead with the salvage on the strength of it.
- Trees missing from the 2026 file are counted as dead wholesale, so that 2016-2026 mortality is reported at about 7 trees per acre per year.
- Original field values are overwritten or deleted with no record of what they were.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
