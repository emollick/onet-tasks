# Load the 2026 season into the vegetation database

[All jobs](../../../README.md) › [Science](../../README.md) › [Forest and Conservation Technicians](../README.md) › everyday assignment for O\*NET task 5574

> **O\*NET task:** Develop and maintain computer databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Load a season of vegetation transect data into a utility's habitat database, refresh its summaries, and turn a Word log of land treatments into a new table. |
|:---|:---|
| Employer (invented) | Middle Platte Public Power & Irrigation District, Habitat Lands, Grand Island, NE |
| To hand over | Updated Excel database workbook (HabitatVegDB\_2026-11.xlsx) |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Sandra Wheeler <swheeler@middleplatteppid.com>  
> **To:** Linh McCoy <lmccoy@middleplatteppid.com>  
> **Date:** Monday, November 9, 2026, 8:52 AM  
> **Subject:** 2026 season into the veg database
>
> Morning Linh,
>
> Field stuff is all in, so it's that time of year. Can you get the 2026 transects into the vegetation database? Same drill as last fall: load the visits and cover, fix up the transect and species tables to match, and add 2026 to the two summary tabs. Deepa pulls straight from those tabs for the annual habitat report, so they need to be right.
>
> Joe's notes cover the odd stuff from the season. Most of the data is the tablet export, and the river units are on the paper sheets Yuki typed up.
>
> One new thing while you're in there. Terrence has been keeping his burns, grazing and spraying in a Word file since 2021 and I can never find anything in it. Let's bring the whole log in as a new table, tblTreatments. One row per treatment per unit, tied to our unit codes, and only the ones that actually got done. I want to be able to filter by unit, year, kind of treatment and target weed, and see acres, what was sprayed and at what rate, and how many pair were out there. Set up the fields however makes sense to you.
>
> What I need back is just the updated workbook, HabitatVegDB_2026-11.xlsx. The usual lines in the change log are plenty, no need for a write-up.
>
> End of next week (the 20th) is fine.
>
> Thanks!  
> Sandra
>
> Attached:
> - HabitatVegDB_2025-12.xlsx
> - 2026_tablet_visits.csv
> - 2026_tablet_cover.csv
> - 2026_paper_sheets.xlsx
> - Joe_2026_field_notes.eml
> - Habitat_treatments_log.docx
> - HL-07_Vegetation_Protocol_rev4.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026\_paper\_sheets.xlsx](inputs/2026_paper_sheets.xlsx) · Excel workbook, 14 KB
- [2026\_tablet\_cover.csv](inputs/2026_tablet_cover.csv) · CSV table, 31 KB
- [2026\_tablet\_visits.csv](inputs/2026_tablet_visits.csv) · CSV table, 2 KB
- [HL-07\_Vegetation\_Protocol\_rev4.pdf](inputs/HL-07_Vegetation_Protocol_rev4.pdf) · PDF, 68 KB
- [HabitatVegDB\_2025-12.xlsx](inputs/HabitatVegDB_2025-12.xlsx) · Excel workbook, 228 KB
- [Habitat\_treatments\_log.docx](inputs/Habitat_treatments_log.docx) · Word document, 38 KB
- [Joe\_2026\_field\_notes.eml](inputs/Joe_2026_field_notes.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HabitatVegDB\_2026-11.xlsx](output/HabitatVegDB_2026-11.xlsx) · Excel workbook, 275 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Sandra,
>
> The updated workbook is ready: `HabitatVegDB_2026-11.xlsx`. The 2026 season is loaded, both summary tabs run through 2026, and Terrence's log is in as tblTreatments. The protocol's pre-load checks all pass. Recalculating 2021–2025 from the tables matched every figure already in both summary tabs, and none of those rows changed.
>
> **For the habitat report (please pass to Deepa)**
> - **Sericea lespedeza at PRC-03 is the first on any unit.** It was in 3 of 10 quadrats at 2.0% mean cover. I marked it state noxious, so it counts in Prairie Creek's noxious cover. I did that from memory of the state list, so please have Anna confirm it.
> - **Martin's Slough is based on two transects.** MSL-02 was never read because of high water. It has a "not read" visit record.
> - **Clarks Bottom now includes CLK-04 in place of CLK-03**, so part of any change from 2025 is the new location. CLK-01 is figured on nine quadrats.
>
> **2026 load**
> - There are 24 visits (23 read) and 1,602 cover records.
> - All of Joe's corrections are in, and the old tablet codes are switched to current ones. The details are in the change log.
> - Four species were added: woolly sedge, sericea lespedeza, great blue lobelia and prairie spiderwort.
>
> **tblTreatments**
> - It has 41 rows, from 2021 through 10/29/26. The two burns that didn't happen (Wood River Bend 3/24/23 and Alda 4/14/26) are left out.
> - Target weed is filtered by species code, for example PHAU7 for Phragmites.
> - Cut-and-stump-treat jobs are under "Tree work", with the herbicide and rate filled in. To see everything that used chemical, filter on Herbicide rather than "Spraying".
> - Three jobs had only a month in the log. They are dated the 1st, marked "Month only", and have no end date.
> - The log names the active ingredient only for Habitat and Rodeo. I filled in the other four products from general knowledge, so Terrence should glance at Milestone, Plateau, Garlon 4 and PastureGard HL.
>
> I dated the change log lines and README November 9, the day of your request.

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

- **Nothing**. Rebuilding the 2026 records and both summary tabs from the field files gave exactly the same figures. Joe's corrections are all made, and every completed treatment is in the new table, ready to filter.
- **Nothing** (counts). All 2026 records match the field data with Joe's corrections applied, both summary tabs recalculate correctly, earlier years are intact, and the treatment table holds every completed job, filterable as asked.
- **Nothing**. Every 2026 record matches the field data with Joe's corrections made. Both summary tabs recalculate exactly, earlier years are untouched, and the treatment table holds every completed job and can be filtered as asked.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The 2026 season is loaded completely and correctly, every field-note exception is handled, and both summary tabs match a fresh calculation from the records. The treatment log is now a filterable table of completed work only. No mistakes were found.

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
| What it does best | Every field oddity was handled correctly, and both summary tabs match an independent recalculation from the loaded records. | All 1,602 new cover records and both summary tabs match an independent recalculation from the field data, with every oddity in Joe's notes handled correctly. | All 1,602 new cover records and both summary tabs match an independent rebuild from the raw field data, with every oddity in Joe's notes handled. |
| What holds it back | Small extras only: active ingredients for some herbicides come from general product knowledge, not the log, though the data dictionary says so. | Small things only: some active ingredients come from general product labels rather than the log, and stump herbicide jobs sit under Tree work, not Spraying. | The treatments table shows target weeds only as plant codes, so someone filtering for a weed must know or look up its code. |
| Why this grade | The season's data went in without errors, the report figures check out, and the new treatments table filters as asked. Most experienced people would slip on at least one of the many traps here. | Every record and summary figure checked out, the traps in the field data were all caught, and the new treatments table filters exactly as asked. Most experienced people would slip somewhere in a load this fiddly. | I rebuilt the season's data and summaries from the source files and found no differences. Old records are untouched, the treatment log is cleanly split and filterable, and cancelled burns are left out. Most professionals would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 1,602 new plant records match the field data with Joe's corrections applied. Both summary tabs recalculate exactly, earlier years are unchanged, and every completed treatment in Terrence's log is there and can be filtered.
- **Nothing** (counts). I rebuilt the 2026 records and both summary tabs from the field data and everything matched. Earlier years are unchanged, every correction is in, and the treatment log is complete and filterable. The weed status it flags is correct.
- **Nothing**. Every 2026 field record matches the tablet and paper sources with the corrections applied. Both summary tabs recalculate exactly, earlier years are untouched, and the treatment table matches Terrence's log and filters as asked.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook is complete and can be relied on. All 2026 field records match the source sheets with every correction applied, both summary tabs recalculate exactly, and the treatment log is fully and accurately converted. Nothing was found wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | about the same |
| What it does best | Every 2026 cover record and both summary tabs match an independent rebuild from the field files, with all of Joe's corrections applied. | Every 2026 record and both summary tabs match an independent recalculation from the source files, with all of Joe's corrections correctly applied. | All 1,602 new cover records and the 2026 unit summary figures match the field data, with every one of Joe's corrections applied. |
| What holds it back | Sericea's noxious status and four herbicide ingredients were filled from memory, leaving Sandra small confirmations to chase. | Target weeds in the treatments table appear only as species codes, so Sandra must know PHAU7 means Phragmites to filter. | Target weeds in the treatments table appear only as plant codes, and stump-spray jobs sit under "Tree work", so filtering takes some know-how. |
| Why this grade | I rebuilt the season's data and summaries from the source files and found no differences. The new treatments table filters as asked, unfinished burns are left out, and the message flags what affects the report. | All 1,602 new records and every summary figure checked out. The treatment log became a clean, filterable table without the two cancelled burns. Most professionals would slip somewhere among this many codes, conversions and exceptions. | I rebuilt the 2026 records and unit summaries from the raw field data and they matched. The treatment log is complete, easy to filter and leaves out cancelled burns. The message flags what needs a second look. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the 2026 load from the tablet CSV and paper sheets, with Joe's corrections and the code changes: 1,602 cover records, all matching tblCover
- CTI-02: 63 percent readings converted to classes independently; all match
- Confirmed form 4123 is an exact copy of 4122; it and TEST-99 are left out; ALD-02 Q6 smooth brome is loaded as 4
- 2026 visits: dates, initials, quadrats read, VOR readings and means, and litter agree with the sources; MSL-02 has 0 quadrats, 8/12 date, blank readings and the reason
- Protocol pre-load checks: no repeated CoverID, no species twice in a quadrat, and quadrats with records match QuadratsRead for every visit
- 2021-2025 rows compared with the 2025-12 file: unchanged, apart from CLK-03 being retired as it should be
- Recalculated sumUnitYear for all 48 unit-years from the tables: every figure matches
- Recalculated sumNoxious for all 136 rows: every figure matches, none missing or extra
- CLK-03 and CLK-04 records: coordinates, azimuth, dates and ReplacedBy agree with Joe's notes; 62 m SSW offset checks
- Four new species: codes, names, families, nativity and noxious status are right; sericea lespedeza is on the Nebraska state list
- tblTreatments read line by line against the Word log: 41 rows, two-unit lines split with the right acres, two cancelled burns left out, rates, pairs and permits match
- Active ingredients for Milestone, Plateau, Garlon 4 and PastureGard HL are correct
- README counts, change log counts and DataDictionary entries agree with the tables; each Excel table covers its full range and has filters
- Claims in the message checked against the workbook: all hold

Inspector 2:

- Rebuilt the 2026 cover load from the tablet CSV and paper sheets, applying Joe's corrections, code changes and percent-to-class conversion: 1,602 records, all matching the submission on transect, quadrat, species and class
- Checked the 2026 visits against the tablet and paper sources (dates, observers, quadrats, VOR and its mean, litter): 24 visits, 23 read. MSL-02 is entered as not read, dated 8/12, and CLK-01 has 9 quadrats
- Recalculated every sumUnitYear row for 2021-2026 from the tables using Protocol 6.1: all 48 rows match
- Recalculated every sumNoxious row from the tables using Protocol 6.2: all 136 rows match, none missing or extra
- Compared the old workbook with the new one: no earlier visit, cover, summary or change log row was altered
- Protocol pre-load checks: no repeated keys or duplicate species in a quadrat, no orphan foreign keys, CoverID runs on unbroken, and quadrats with records match QuadratsRead
- CLK-03 retirement and CLK-04 setup match Joe's notes. The coordinates work out to 62 m SSW of the old pin
- The four new species have every needed field filled, with correct symbols, families and nativity. Sericea lespedeza as noxious agrees with my knowledge of the Nebraska list, and the message flags it for confirmation
- Traced the treatments log line by line to tblTreatments: 41 rows with correct split acres, dates, rates, pairs and permits. The two cancelled burns are left out
- Active ingredients for Milestone, Plateau, Garlon 4 and PastureGard HL are correct
- README counts, DataDictionary entries, change log counts (41 code changes, 63 CTI-02 records, 31 summary rows), Excel table ranges and date formats are all correct
- The message's figures and claims agree with the workbook

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. tblVisits gains 24 rows for 2026 (17 tablet, 6 paper, plus MSL-02 as a not-read visit dated 2026-08-12 with QuadratsRead 0), for 144 in total. TEST-99 and the second PRC-02 form are left out; CLK-01 has QuadratsRead 9; CLK-03 has no 2026 visit.
   - The work **agrees**
2. tblCover gains 1,602 rows (1,268 tablet = 1,355 raw less 4 practice and 83 duplicate; 334 paper), for 9,586 in total, CoverID 7985 to 9586. CTI-02 percents become classes, ALD-02 quadrat 6 BRIN2 is class 4, old codes BRJA/AGSM/BUDA/SAEX and common names become current codes, and no UNK codes remain.
   - The work **agrees**
3. tblSpecies gains 4 rows, for 74: CAPE42 Carex pellita (Cyperaceae, sedge/rush, perennial, native), TROC Tradescantia occidentalis (Commelinaceae, forb, perennial, native), LOSI Lobelia siphilitica (Campanulaceae, forb, perennial, native), LECU Lespedeza cuneata (Fabaceae, legume, perennial, introduced, NE\_Noxious = Y). Records loaded: 7, 2, 2 and 3.
   - The work **agrees**
4. tblTransects: CLK-03 set to Retired 2026-07-14 with ReplacedBy CLK-04; CLK-04 added (E 587656, N 4555601, azimuth 70, 50 m, established 2026-07-14, Active). 26 rows in total.
   - The work **agrees**
5. sumUnitYear 2026, as native / introduced / relative native / noxious / bare / litter / richness / VOR: ALD 101.5/29.9/77.2/0.8/12.8/39.8/18/5.00; CLK 33.4/35.9/48.2/4.2/8.5/34.6/12/3.79; CTI 35.3/35.3/50.0/10.1/12.2/37.1/13/3.79; LPS 49.9/3.1/94.2/0.0/12.4/37.8/19/1.75; MSL (2 transects) 46.8/17.8/72.5/0.8/10.3/31.5/13/4.81; PRC 78.8/20.4/79.4/1.5/12.2/33.8/17/4.67; SHO 77.6/15.8/83.1/2.1/7.6/28.8/16/4.08; WRB 91.5/10.4/89.8/0.7/28.5/14.5/16/4.83. TransectsRead is 3 everywhere except MSL. 48 rows in total. The 2021-2025 rows recompute exactly from the tables and do not change.
   - The work **agrees**
6. sumNoxious gains 23 rows for 2026 (136 in total): 6 CIAR4, 5 CANU4, 4 PHAU7, 4 TARA, 3 LYSA2, 1 LECU. Highest is PHAU7 at CTI-02, 60% frequency and 20.5% cover. LECU at PRC-03 is 30% frequency and 2.0% cover.
   - The work **agrees**
7. tblTreatments has 41 rows: 38 log lines less 2 burns never done (WRB 3/24/23, ALD 4/14/26) plus 5 lines that cover two units and split in two. By year 2021-2026: 5, 8, 6, 7, 6, 9. Oct 2021, Dec 2022 and Nov 2024 entries start on the 1st and say month only.
   - The work **agrees**
8. The new table is described in DataDictionary, README counts and version are brought up to date, and tblChangeLog has new lines from ChangeID 12 on.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
