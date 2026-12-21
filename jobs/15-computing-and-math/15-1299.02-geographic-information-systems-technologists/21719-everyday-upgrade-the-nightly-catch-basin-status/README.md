# Upgrade the nightly catch basin status script

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21719

> **O\*NET task:** Perform computer programming, data analysis, or software development for Geographic Information Systems (GIS) applications, including the maintenance of existing systems or research and development for future enhancements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a mosquito control contractor's Python GIS script to read a new field app's data, fix matching errors, and prove the results with two runs. |
|:---|:---|
| Employer (invented) | Calumet Vector Control, Inc., Chicago, IL |
| To hand over | Updated Python script and settings file, with CSV outputs and log |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Elizabeth Wallace <ewallace@calumetvector.com>  
> **To:** Austin Bryant <abryant@calumetvector.com>  
> **Cc:** Keith Lewis <klewis@calumetvector.com>  
> **Date:** Monday, December 14, 2026, 8:12 AM  
> **Subject:** basin_status.py 3.0, due Friday
>
> Austin,
>
> CR-2026-11 is approved. Please bring basin_status.py from 2.3 to 3.0. The change request is attached and it is the specification. Build all eight items and nothing else.
>
> Edit the existing script; do not start a new one. Yuki's replacement will be maintaining it, so keep it one readable file and add a proper change log entry at the top.
>
> By noon Friday, December 18, send me one folder with:
>
> 1. basin_status.py, version 3.0.
> 2. basin_status.ini, set up for the September 30 run below.
> 3. The output of a run as of 2026-09-30 using both the handheld file and the Ward 10 Field Maps file: the status CSV, the unmatched CSV and the log.
> 4. compare_20260714.csv, the July 14 check described in the change request. Every changed value has to trace to item 3 or item 4. If one doesn't, the script is wrong, so fix it before you send it.
>
> Two things I will check first. Columns 1 to 10 of the status file must stay exactly where they are, because the Ops dashboard reads by position. And I will run your script from a clean copy of the folder with the same command line we use now, so no paths from your own machine.
>
> Keith's crews will work from the September 30 list when they plan the spring start, so the numbers have to be right. Leave the inventory and the treatment files as they are.
>
> In your reply, give me the September 30 count for each status and the run time at 2027 volume. I don't need a separate write-up.
>
> Elizabeth
>
> Elizabeth Wallace  
> GIS & Data Systems Manager  
> Calumet Vector Control, Inc., Chicago

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CR-2026-11\_basin\_status.docx](inputs/CR-2026-11_basin_status.docx) · Word document, 40 KB
- [basin\_status.ini](inputs/basin_status.ini) · INI file, 1 KB
- [basin\_status.py](inputs/basin_status.py) · Python code, 6 KB
- [basin\_status\_20260714.csv](inputs/basin_status_20260714.csv) · CSV table, 205 KB
- [catch\_basins.csv](inputs/catch_basins.csv) · CSV table, 219 KB
- [fieldmaps\_ward10\_2026-09.geojson](inputs/fieldmaps_ward10_2026-09.geojson) · map data, 380 KB
- [products.csv](inputs/products.csv) · CSV table, 1 KB
- [treatments\_handheld\_2026.csv](inputs/treatments_handheld_2026.csv) · CSV table, 375 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [basin\_status.ini](output/basin_status.ini) · INI file, 1 KB
- [basin\_status.py](output/basin_status.py) · Python code, 13 KB
- [catch\_basins.csv](output/catch_basins.csv) · CSV table, 219 KB
- [compare\_20260714.csv](output/compare_20260714.csv) · CSV table, 3 KB
- [fieldmaps\_ward10\_2026-09.geojson](output/fieldmaps_ward10_2026-09.geojson) · map data, 380 KB
- [out/basin\_status.log](output/out/basin_status.log) · log, 1 KB
- [out/basin\_status\_20260930.csv](output/out/basin_status_20260930.csv) · CSV table, 234 KB
- [out/unmatched\_20260930.csv](output/out/unmatched_20260930.csv) · CSV table, 9 KB
- [products.csv](output/products.csv) · CSV table, 1 KB
- [treatments\_handheld\_2026.csv](output/treatments_handheld_2026.csv) · CSV table, 375 KB

Covering note. The graders had it too.

> Elizabeth,
>
> Version 3.0 of `basin_status.py` is ready, with all eight items in CR-2026-11 built and nothing else.
>
> **September 30 status, 2,227 active basins**
>
> | Status | Basins |
> |---|---|
> | CURRENT | 1,734 |
> | DUE | 384 |
> | OVERDUE | 79 |
> | NEVER | 30 |
>
> I recalculated the September 30 columns with separate code, and every value agreed. Another 88 records could not be used and are in the unmatched file: 57 NO_BASIN, 16 NO_GPS, 12 LOW_ACC and 3 BAD_PROD.
>
> **Run time at 2027 volume:** about 8 seconds for 84,000 made-up basins and 250,000 made-up Field Maps records. That was on one 2.1 GHz server core, not an office PC.
>
> **July 14 check:** 88 values changed in 46 basins, and all of them trace to the two items.
> - **Item 3:** 52 values in 14 basins.
> - **Item 4:** 36 values in 32 basins.
>
> **To run it:** `python basin_status.py --config basin_status.ini --asof 2026-09-30`. All paths are relative. I added unchanged copies of the inventory, product and treatment files so the folder runs by itself.
>
> **For Keith**
> - CURRENT means covered on September 30, not in spring. Of the 1,734, 1,562 run out in October 2026 and 172 (Natular XRT) last until late March 2027.
> - Three Ward 10 treatments were entered as product OTHER, so they don't count. CB-105027 shows OVERDUE although a crew recorded an OTHER product there on September 24.
> - Eight Field Maps treatments were submitted 124 to 496 ft from the basin tapped. They count, as the CR says. If the tap was wrong, CB-104684 would be OVERDUE and CB-105955 would be DUE; both now show CURRENT.
>
> **Before the January install**
> - I ran it on Python 3.13. On 3.11 I could only confirm that it compiles, because the libraries weren't available there. Please do one test run on GISAPP02.
> - Handheld records have no time of day. If a basin has a handheld and a Field Maps record on the same date, the Field Maps one is treated as the later. This doesn't occur in the 2026 data.
> - The change log entry is dated December 14 with Austin's initials. The run log shows December 11 because that is what my machine's clock reads.
>
> Files are in output/:
> - basin_status.py
> - basin_status.ini
> - compare_20260714.csv
> - out/basin_status_20260930.csv
> - out/unmatched_20260930.csv
> - out/basin_status.log
> - catch_basins.csv
> - products.csv
> - treatments_handheld_2026.csv
> - fieldmaps_ward10_2026-09.geojson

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

- **Nothing**. The script runs from a clean copy and reproduces its files exactly. An independent recalculation matched every September 30 row, all 88 July changes are correctly listed, and a full-size test finished in seconds.
- **Nothing** (counts). The script runs from a clean copy and reproduces its output exactly. An independent recalculation matched every September 30 row, all July 14 changes are accounted for, and a full 2027-size run took seconds.
- **Nothing**. The script runs from a clean copy and reproduces its files. A separate recalculation matched every September 30 row, and the July 14 comparison is complete. It finishes in seconds at 2027 volume.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The script does all eight requested changes, runs from a clean copy and finishes in seconds at 2027 volume. An independent recalculation matched every row of the September 30 list, the unmatched file and the July 14 comparison. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every status row, unmatched record and July 14 change matched an independent recalculation, and the script runs cleanly from a copied folder. | All 2,227 September 30 basin rows matched an independent recalculation, so crews can plan the spring start from the list. | All eight changes work, and an independent recalculation matched every basin in the September 30 file and every line of the July 14 comparison. |
| What holds it back | No reply message is in the folder, so the status counts and run time must be read from the log and change log. | The folder has no reply stating the status counts and run time; the reader must find them in the log and change log. | No covering reply is in the folder, so the status counts and run time must be read from the log and change log. |
| Why this grade | All eight requested changes are built correctly, and the September list can be trusted for crew planning. The script stays one readable file, runs far inside the time limit, and every July difference traces to an allowed cause. | The script runs from a clean copy, meets all eight requested changes and gives correct results. The July check is exact and large runs take seconds. Most professionals would slip on at least one of the fussy rules. | The script runs from a clean copy and reproduces its results exactly. It handles the easy-to-miss rules correctly and finishes in seconds at 2027 volume. Most professionals would slip on at least one rule. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script runs from a clean copy and reproduces the delivered files. A separate recalculation matched every September 30 row and all 88 July 14 changes. All eight requested items are built, and the message gives the counts and run time.
- **Nothing** (counts). The script runs from a clean copy and reproduces the delivered files. Separate recalculation matched every September status, all 88 July changes are accounted for, the dashboard columns have not moved, and it runs well inside the time limit.
- **Nothing**. The script runs from a clean copy and gives the same results as delivered. A separate recalculation matched every September 30 status, the July 14 comparison is complete, and a full-size test finished in seconds.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The updated script does all eight things requested, runs from a clean copy, and its September 30 and July 14 results match an independent recalculation exactly. It easily meets the speed limit, and the covering message is accurate. No mistakes were found.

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
| What it does best | All eight changes are built correctly, and the script reruns from a clean folder to exactly the delivered status counts and unmatched list. | All eight changes are built correctly; an independent rebuild matched every September 30 status value, every unmatched record and all 88 July 14 differences. | All eight changes work, and an independent recalculation matched every September 30 treatment, due-date and visit value for all 2,227 basins. |
| What holds it back | It was never run on the server's Python 3.11, and the reply adds more notes than the manager asked for. | It was not run on the server's Python 3.11, so one test run is still needed before the January install, as the message openly says. | It was run only on Python 3.13, so the manager must still do a test run on the 3.11 server. |
| Why this grade | The script follows the specification, reruns cleanly and gives the same numbers. Every July 14 change is assigned to an allowed cause. The reply also warns about misleading statuses that many professionals would not mention. | The script runs from a clean folder with the usual command, reproduces its delivered files exactly, and finishes in seconds at 2027 volume. The short reply also flags doubtful field records that crews should know about. | The script runs from a clean copy and reproduces its delivered files exactly. The July check is complete, the dashboard columns are untouched, and the reply flags doubtful field records that most people would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the submitted script from a clean copy with the stated command: the Sept 30 status and unmatched CSVs came out byte-identical to those delivered
- Wrote a separate implementation of CR-2026-11 from the inputs: all 2,227 rows and 12 columns matched, as did the row order and the counts 1,734 CURRENT, 384 DUE, 79 OVERDUE and 30 NEVER
- Unmatched file: all 88 records, reason codes (57 NO\_BASIN, 16 NO\_GPS, 12 LOW\_ACC, 3 BAD\_PROD), nearest basin, distances and sort order matched my own calculation
- July 14 check: reproduced the v2.3 file exactly, then derived the changes independently; all 88 values and their item 3 or 4 attribution matched (52 values in 14 basins, 36 in 32)
- Ran under Python 3.11 with pandas 2.1.4, numpy 1.26, scipy 1.11 and pyproj 3.6: same Sept 30 output, no errors
- Speed: 84,000 made-up basins and 250,000 made-up Field Maps records finished in about 4 s here, well under the 2-minute limit and consistent with the 8 s reported
- Edge cases: an empty GeoJSON and an as-of date before any record both ran cleanly
- Message claims checked: 1,562 run out in October and 172 in late March 2027; eight far taps at 124 to 496 ft; CB-104684 and CB-105955 fallback statuses; the CB-105027 OTHER record; no same-day handheld and Field Maps overlap. All true
- Inventory, product, handheld and Field Maps files are byte-identical to the inputs; ini paths are relative; columns 1 to 10 are unchanged; the change log entry is present with the run time

Inspector 2:

- Wrote separate brute-force code from the change request and compared the 2026-09-30 status file: all 2,227 rows, 12 columns and the row order match (CURRENT 1,734, DUE 384, OVERDUE 79, NEVER 30).
- Recomputed the unmatched file independently: all 88 rows, coordinates, reasons, nearest IDs, distances and sort order match (57 NO\_BASIN, 16 NO\_GPS, 12 LOW\_ACC, 3 BAD\_PROD).
- Ran the submitted script from a clean copy of the folder with the current command line: both CSVs came out byte-identical to those handed in.
- Ran version 3.0 on the handheld file alone for 2026-07-14 and compared it with the version 2.3 file: 88 changed values, exactly those in compare\_20260714.csv.
- Rebuilt an item-3-only version of the July 14 run to check attribution: all ITEM values are right (item 3: 52 values in 14 basins; item 4: 36 values in 32 basins).
- Checked the projection: EPSG:4269 and EPSG:4326 to EPSG:3435 give the same coordinates, so no datum shift. UTC to Chicago dates match.
- Ran made-up data of 84,000 basins and 250,000 Field Maps records: finished in 2.8 s here, well under 2 minutes and consistent with the stated 8 s on a slower core. An empty Field Maps file also runs.
- Checked the message's notes for Keith: 1,562 October expiries, 172 in late March 2027, three OTHER records, eight taps 124 to 496 ft away, and the effect on CB-104684, CB-105955 and CB-105027 are all correct.
- Confirmed the inventory, product and treatment files are byte-identical to the inputs, the paths in the ini are relative, columns 1 to 10 are unchanged, and the change log entry is present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. September 30, 2026 status counts over 2,227 active basins: CURRENT 1,734, DUE 384, OVERDUE 79, NEVER 30 (handheld plus Field Maps files, active basins only, longest-cover rule, 7-day window).
   - The work **agrees**
2. Unmatched file as of September 30 has 88 records: NO\_BASIN 57 (46 handheld, 11 Field Maps), NO\_GPS 16 (13 handheld, 3 Field Maps), LOW\_ACC 12, BAD\_PROD 3 (product OTHER). 8,654 records are read; 977 match by tapped ID and 7,589 by location, including 9 whose tapped ID is a retired basin.
   - The work **agrees**
3. July 14 check: 46 basins and 88 values change in columns 1 to 10. Item 3 accounts for 14 basins and 52 values, item 4 for 32 basins and 36 values (32 NEXT\_DUE, 4 STATUS). No basin is affected by both and nothing else changes.
   - The work **agrees**
4. Version 3.0 status counts for July 14: CURRENT 1,889, DUE 224, OVERDUE 68, NEVER 46, against 1,876, 227, 76 and 48 in the version 2.3 file.
   - The work **agrees**
5. Double submissions: 24 repeat treatments (same basin, product and local date) are left out of N\_TREAT as of September 30; none in the handheld file.
   - The work **agrees**
6. LAST\_RESULT as of September 30: T 2,141, O 29, D 25, B 15, blank 17. The two new columns come after N\_TREAT, as columns 11 and 12.
   - The work **agrees**
7. UTC times must become Chicago dates: 111 Field Maps visits fall on the next day in UTC. Using UTC dates gives wrong counts (CURRENT 1,754, DUE 364).
   - The work **agrees**
8. Matching needs a spatial index (such as a k-d tree) so that 84,000 basins and 250,000 records finish in under 2 minutes; the version 2.3 loop would take over an hour.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
