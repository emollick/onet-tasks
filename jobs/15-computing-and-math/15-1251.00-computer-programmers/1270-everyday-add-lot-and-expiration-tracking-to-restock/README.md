# Add lot and expiration tracking to Restock

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Programmers](../README.md) › everyday assignment for O\*NET task 1270

> **O\*NET task:** Write, update, and maintain computer programs or software packages to handle specific jobs such as tracking inventory, storing or retrieving data, or controlling other equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update an ambulance company's supply restocking program to track lots and expiration dates, load the starting lot count, and produce one night's pick, pull and reorder files. |
|:---|:---|
| Employer (invented) | Panorama Ambulance Service, Inc., Bakersfield, CA |
| To hand over | Updated Python program, lot loader, SQLite database and five CSV files |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lorraine Clark, IT Manager <lclark@panoramaambulance.com>  
> **To:** Igor Walsh  
> **Cc:** Malia Luna  
> **Date:** Wednesday, March 11, 2026, 8:12 AM  
> **Subject:** Restock 3.0, lot tracking (CR-2026-014), due Friday noon
>
> Igor,
>
> Malia's change request for lot and expiration tracking is approved. Please update restock.py to 3.0 and write the loader that goes with it. The CR is the specification. Follow it exactly, including file names, column order and sort order. Anything it doesn't mention stays the way 2.4 does it.
>
> The attached supply.db is a copy of production from Tuesday morning, after the 3/9 run. Production ran 2.4 that night as usual, so this copy is yours to work on. Take it through Tuesday in this order:
>
> 1. Load Jacob and Aaron's lot count.
> 2. Receive receipts_2026-03-10.csv.
> 3. Run the restock for 2026-03-10 with that night's station counts.
>
> I have also attached the 3/9 pick list so you can see what the night tech gets now.
>
> Send me one folder with:
>
> - restock.py, version 3.0
> - load_lots.py
> - supply.db as it stands after the three steps
> - every CSV those steps produce: lot differences, pick list, shorts, pull list and reorder
>
> Malia will check the pick list and the pull list against the shelves line by line, so the files have to come from the programs, with nothing fixed by hand afterward.
>
> The supply room PC has Python 3.11 and openpyxl and nothing else. Don't use anything that needs another install. Keep it as a command-line program with the same commands. The night tech's batch file calls "receive" and "run" with the arguments they take today, and I don't want to touch it.
>
> If a step fails partway, the database must be left as it was before that step started. Update the change history at the top of restock.py like the earlier versions.
>
> I need this by noon Friday so Malia has the afternoon to check it before Monday's go-live.
>
> Lorraine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CR-2026-014\_Lot\_Tracking.docx](inputs/CR-2026-014_Lot_Tracking.docx) · Word document, 40 KB
- [Central\_Supply\_Lot\_Count\_2026-03-10.xlsx](inputs/Central_Supply_Lot_Count_2026-03-10.xlsx) · Excel workbook, 13 KB
- [picklist\_2026-03-09.csv](inputs/picklist_2026-03-09.csv) · CSV table, 16 KB
- [receipts\_2026-03-10.csv](inputs/receipts_2026-03-10.csv) · CSV table, 1 KB
- [restock.py](inputs/restock.py) · Python code, 9 KB
- [station\_counts\_2026-03-10.csv](inputs/station_counts_2026-03-10.csv) · CSV table, 25 KB
- [supply.db](inputs/supply.db) · SQLite database, 484 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [load\_lots.py](output/load_lots.py) · Python code, 7 KB
- [lot\_differences.csv](output/lot_differences.csv) · CSV table, 1 KB
- [picklist\_2026-03-10.csv](output/picklist_2026-03-10.csv) · CSV table, 19 KB
- [pull\_2026-03-10.csv](output/pull_2026-03-10.csv) · CSV table, 1 KB
- [reorder\_2026-03-10.csv](output/reorder_2026-03-10.csv) · CSV table, 2 KB
- [restock.py](output/restock.py) · Python code, 19 KB
- [shorts\_2026-03-10.csv](output/shorts_2026-03-10.csv) · CSV table, 4 KB
- [supply.db](output/supply.db) · SQLite database, 548 KB

Covering note. The graders had it too.

> Lorraine,
>
> Restock 3.0 is ready for Malia to check. I took your copy of supply.db through the three Tuesday steps on Python 3.11, and every CSV is exactly as the programs wrote it. I then worked out the same night separately from the raw files, and all five CSVs and the lot balances matched. I also forced errors partway through each step, and supply.db stayed as it was each time. I couldn't test on Windows or over ODBC, so please have Olivia open her workbook against this copy before Monday.
>
> **Tuesday's results**
> - **Lot count:** 123 lots loaded. 8 items differ from the system quantity.
> - **Receipts:** all 15 lines loaded.
> - **Pick list:** 258 lines, 916 units. Stations are short on 11 items.
> - **No count:** Shafter (7) sent none, so it gets nothing. Lamont (5) missed item 5055 and Tehachapi (11) missed 6030.
>
> **For Malia**
> - **Epinephrine 1 mg/mL (3041):** none is left that may be issued. The 46 vials on the shelf are inside the 90-day limit and are on the pull list. Aspirin (3020) is the same, with 26 bottles.
> - **Ondansetron ODT (3070):** Truxtun has none and gets none. East Niles stays under minimum. Under the new shortage rule the stations with longer drives took all 60.
>
> **Monday, in this order**
> 1. Back up supply.db. Version 2.4 cannot run on it once the lots are loaded.
> 2. Put both programs in the folder. "Receive" and "run" refuse to work until the lots are loaded.
> 3. Count before any deliveries are received, and run load_lots.py on that count.
> 4. Receive Monday's deliveries.
>
> **What changes from Monday**
> - `trace` can't show a PO or received date for lots loaded from the count. That includes this week's deliveries, because 2.4 doesn't keep the lot.
> - "stock" now adds up the lots and can't be edited. Any manual correction goes in the "lot" table.
>
> **Where the CR was silent, I chose**
> - Receive and the loader reject a quantity that isn't whole issue packs.
> - The loader stops if any item is missing from the count sheet, rather than assuming zero. Empty bins need a 0 line, as Jacob and Aaron did.
> - If a run fails, it also removes its CSVs, so nobody picks from a run that didn't happen.
>
> The run_log time for 3/10 reads 2026-12-11 because my test machine's clock is wrong. It affects nothing else.
>
> Everything is in output/:
> - restock.py
> - load_lots.py
> - supply.db
> - lot_differences.csv
> - picklist_2026-03-10.csv
> - shorts_2026-03-10.csv
> - pull_2026-03-10.csv
> - reorder_2026-03-10.csv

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

- **Nothing**. Rerunning the programs reproduced every file exactly, and a separate calculation from the written rules gave the same picks, shortages, pull list and reorders. A run made to fail partway left the database untouched.
- **Nothing** (counts). I re-ran all three steps and got the same files. My own separate calculation matched every list and the final stock. Failed steps left the database unchanged, and the night tech's commands work as before.
- **Nothing**. Rerunning the three steps reproduced every file and the database. The shortage sharing, expiration rules and lot tracing follow the specification, and failed steps left the database untouched. It is ready for Malia's check.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The programs do what the change request asks, and rerunning them gives exactly the files handed in. The pick, shorts, pull and reorder lists match an independent recalculation, and steps that fail partway leave the database unchanged. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | The lot picking and shortage sharing follow the spec exactly; an independent recalculation matched all 258 pick lines and every remaining lot balance. | It follows the change request exactly, and rerunning all three steps reproduces every delivered file and the database. | Re-running the three steps on the original files reproduces every CSV exactly, and the lot, shortage and expiration rules follow the change request. |
| What holds it back | It arrives without a covering note on choices made, such as the loader refusing a count sheet that omits any item. | It comes with no covering note, so Malia gets no summary of skipped counts, new tables or choices made. | No cover note points out things Malia should know, such as one epinephrine item whose remaining stock is all too short-dated to issue. |
| Why this grade | Rerunning the programs on the original files reproduced every delivered file exactly, and the picks matched an independent check. Failed steps left the database untouched. Most programmers would miss at least one of the specification's traps. | The programs ran cleanly, gave identical files, refused repeat loads and bad receipts, and left the database untouched after failures. Tricky rules on month-only dates, shortages and expired discontinued items are right. Most professionals would slip somewhere. | The programs run cleanly, reproduce the delivered files exactly and handle the awkward cases, such as month-only dates, split lots and undoing a failed step. Most experienced programmers would slip on at least one of these. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reran all three steps on fresh copies and got identical files and stock balances. The programs follow the change request, undo failed steps cleanly, and the message explains the choices made and how to go live.
- **Nothing** (counts). I reran all three steps on the original data and got identical files and stock balances. The programs follow the change request, and the message explains the choices made and what to do on Monday.
- **Nothing**. Rerunning the three steps reproduced every file exactly, and a separate calculation of what each station should receive matched. The programs follow the change request, refuse repeat loads, and the message explains the choices made.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The programs follow the change request. Re-running them reproduces every file, a separate calculation from the raw counts matches line by line, and failed steps leave the database untouched. Nothing wrong was found, and the covering message is accurate and flags the key shortages.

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
| What it does best | The programs follow the change request exactly, and rerunning all three steps reproduces every delivered file and the database stock balances. | The programs reproduce every delivered file exactly, and an independent recalculation matches all 258 pick lines, including the tricky shortage rule. | It follows every rule in the change request, and rerunning the programs reproduces all five delivered files exactly. |
| What holds it back | The purchasing workbook's database connection and the Windows supply PC were not tested, though the message says so plainly. | Some added strictness, such as rejecting part packs or missing count lines, could stop a load and goes slightly beyond the specification. | Windows and the purchasing workbook's database connection were not tested, and the run log carries a wrong clock date, though both are disclosed. |
| Why this grade | Everything requested is there and works when rerun. The tricky expiration, lot and shortage rules are handled correctly, failures leave the database untouched, and the message warns about go-live order and stock that needs attention. | Everything requested is there and works. Rerunning it gave identical files, failed steps are designed to leave the database untouched, and the message warns about drug shortages and gives a safe go-live order. Most professionals would miss something. | The programs do what was specified, undo themselves safely on failure and reproduce the delivered files exactly. The cover note flags urgent drug shortages and gives a sound go-live order, which most programmers would leave out. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran all three steps from the original supply.db with the submitted programs: all 5 CSVs came out byte-identical, and the database matched except for the run\_log timestamp, which the message discloses.
- Wrote a separate calculation from the raw inputs (lot count, receipts, recounts, shelf life, shortage rule): 258 pick lines and 916 units, with every pick line, lot balance, pull row and reorder row matching.
- Lot count: month/year expirations go to month end, overflow lines are added together, and undated items are carried as NOLOT. 8 differences are listed, as claimed.
- Shortage rule: minimum first by longest drive, then one pack at a time by lowest percent of par. The independent calculation gave the same allocations, and the message's ondansetron, epinephrine and aspirin statements hold.
- Stock view returns one row for all 85 items, the shelf\_life table matches the CR, and pre-3.0 pick history is unchanged with no lot.
- Bad receipts (missing lot or expiration, conflicting expiration on file or within the file, invalid date): the line was reported, nothing was loaded and the database file was unchanged.
- Forced file-write failures during run and load\_lots: the database was unchanged and the partial CSVs were removed.
- Second load, second receive and second run were all refused. Version 3.0 on a 2.4 database stops with a clear message.
- onhand and trace were run on Python 3.11 for count-loaded, received, mixed and NOLOT lots: the output was correct.
- Column order, sort order, file names, command arguments, change history and the message's counts were checked against the brief and the CR: all agree.

Inspector 2:

- Re-ran load, receive and run from the original inputs: all five CSVs came out byte-identical to the submission, and supply.db matched except for the run\_log clock time
- Wrote a separate calculation from the raw count workbook, receipts and station counts: all 258 pick lines (lots, quantities, CRIT flags, sort order) and every lot balance matched
- Recalculated the pull list (9 lots) and the reorder file (48 items, usable and on-hand): both matched
- Shortage rule (longest drive to minimum, then lowest percent of par by pack): matched my own version on every short item
- Station count handling: code is identical to 2.4, and recounts, the inactive item, the missing station and the missed items are treated the same way
- Month/year expirations, the overflow-shelf lines, NOLOT items and numeric lot numbers all load correctly, including an Excel mmm-yy date cell
- Python 3.11: both programs ran and gave the same output files
- Forced failures in the loader, receive (missing lot, conflicting expiration, repeat file) and run (blocked CSV): database dump was unchanged each time, and the run's partial CSVs were removed
- A second load and a second run for the same date are both refused
- stock view: 85 rows, zeros included, with item\_no and qty\_on\_hand; integrity and foreign key checks are clean
- onhand and trace show lots, expirations, PO, issues and remaining quantity as the CR asks
- Message claims checked and true: 123 lots, 8 differences, 15 receipts, 258 lines and 916 units, 11 short items, epinephrine 46, aspirin 26, the ondansetron outcome, and 2.4 failing on the new database

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Lot load: the count sheet's 135 lines give 122 lots with stock and 4,652 units, against 4,668 in the system. Eight items differ: 1040 -5, 1058 -2, 2013 -10, 3071 -2, 5015 +10, 5060 +1, 6011 -3, 7031 -5. MM/YYYY dates become month end, and overflow-shelf lines are added together.
   - The work **agrees**
2. Pick list for 2026-03-10: 258 lines, 916 units, 35 lines flagged CRIT. Exactly two station/items split across two lots: station 3 item 3018 (J75114 x1, 634718 x1) and station 4 item 3040 (H70988 x2, H71406 x3). Later recounts win, and station 7 (no count) gets nothing.
   - The work **agrees**
3. Shorts: 72 lines, 368 units short, across 11 items: 1010, 1031, 2040, 3020, 3040, 3041, 3055, 3070, 4030, 5035, 6012, as follows from need less usable stock and the shortage rule.
   - The work **agrees**
4. Item 3040 (30 available, 80 needed) is allocated station 1: 3, 2: 0, 3: 5, 4: 5, 5: 2, 6: 4, 8: 3, 9: 1, 11: 4, 12: 3. The minimum pass, longest drive first, uses 14; the lowest-percent-of-par pass uses the other 16.
   - The work **agrees**
5. Item 2040 (40 available in packs of 2, 86 needed) is allocated station 1: 4, 2: 4, 3: 4, 4: 2, 5: 0, 6: 4, 8: 4, 9: 6, 11: 8, 12: 4. No station is below minimum, so only the percent-of-par pass applies.
   - The work **agrees**
6. Pull list: 9 lots, 130 units. EXPIRED: 1058/202459 (4), 3047/508489 (2), 5025/MX24155A (3). SHORT DATED: 2030/4211466 (35, 53 days), 2041/Y663836 (14, 51), 3020/A14698 (12, 21), 3020/D83412 (14, 82), 3041/49-323-LL (22, 51), 3041/H37689 (24, 82). Lot 72C2484900 of item 1055 is exactly 30 days out and may be issued.
   - The work **agrees**
7. Reorder file: 48 items. Items 2030 (105 usable of 140), 3020 (0 of 26) and 3041 (0 of 46) are on it only because usable quantity is tested instead of total on hand.
   - The work **agrees**
8. After all three steps central supply holds 4,328 units, 4,198 of them usable on the run date. The stock name still returns one row for each of the 85 items on file, including zeros, derived from the lots. Trace of 3040 lot H70988 shows PO-41482 received 2026-03-10, issues to stations 1 (3), 3 (5) and 4 (2), and 0 left.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
