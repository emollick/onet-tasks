# Clean three years of refrigeration work orders

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Scientists](../README.md) › everyday assignment for O\*NET task 21826

> **O\*NET task:** Clean and manipulate raw data using statistical software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Merge two messy maintenance-system exports from a grocery chain into one clean refrigeration work order table, with the script and a cleaning log. |
|:---|:---|
| Employer (invented) | Brannock Markets, Inc., Pittsburgh, PA |
| To hand over | Clean CSV table, cleaning script and Excel cleaning log |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 16) |
| Left for a person after the AI | **12 minutes**, so 98.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 12 minutes, 12 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Data request DR-2291**  
> **Opened:** Mon, Jan 12, 2026  
> **Requester:** Thuy Moreno, Store Operations Analytics, Brannock Markets  
> **Queue:** Data Science  
> **Needed by:** Fri, Jan 23, 2026  
> **Subject:** Clean up the refrigeration work orders, Pittsburgh South
>
> Hey there,
>
> Sergio Jenkins is starting a repeat-failure model for store refrigeration in February, and he needs one clean work order table to build it on. Right now we have two raw exports: MaintLog, the old system, and StoreServe, which replaced it last June. They don't look much alike, and the old one is pretty scruffy.
>
> Could you turn them into a single table for the 42 Pittsburgh South stores, reactive refrigeration work only, opened 2023 through 2025? One row per work order. Sergio wrote up the columns, codes, flags and what to drop in `wo_table_layout.xlsx`, so please stick to that. Tyler Pruitt's email covers the quirks in the exports. Worth reading first.
>
> What I need back:
>
> 1. `refrig_work_orders_clean.csv`, the finished table.
> 2. The script that makes it from the raw files, Python or R, whichever you like. We'll do the other regions later, so it should run start to finish without hand edits.
> 3. `cleaning_log.xlsx`, with:
>    - row counts from raw to final for each system, by drop reason
>    - how many rows got each flag
>    - which vendor spellings went to which vendor ID
>    - the work orders that ended up with no asset ID, with store, raw tag and description. Aisha Garcia's refrigeration team will go through those.
>
> No modeling or charts needed, Sergio's got that part.
>
> Attached:
> - `maintlog_wo_export.csv`
> - `storeserve_visit_export.csv`
> - `refrig_asset_register.xlsx`
> - `store_list.csv`
> - `wo_table_layout.xlsx`
> - `RE_work_order_exports.eml`
>
> Thanks a bunch!  
> Thuy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RE\_work\_order\_exports.eml](inputs/RE_work_order_exports.eml) · email, 2 KB
- [maintlog\_wo\_export.csv](inputs/maintlog_wo_export.csv) · CSV table, 1.2 MB
- [refrig\_asset\_register.xlsx](inputs/refrig_asset_register.xlsx) · Excel workbook, 89 KB
- [store\_list.csv](inputs/store_list.csv) · CSV table, 3 KB
- [storeserve\_visit\_export.csv](inputs/storeserve_visit_export.csv) · CSV table, 517 KB
- [wo\_table\_layout.xlsx](inputs/wo_table_layout.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [build\_refrig\_work\_orders.py](output/build_refrig_work_orders.py) · Python code, 30 KB
- [cleaning\_log.xlsx](output/cleaning_log.xlsx) · Excel workbook, 23 KB
- [refrig\_work\_orders\_clean.csv](output/refrig_work_orders_clean.csv) · CSV table, 1.1 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Thuy,
>
> The clean table is ready: 4,804 reactive refrigeration work orders across the 42 stores, 3,772 from MaintLog and 1,032 from StoreServe. I rebuilt the row selection, times, hours, costs and refrigerant separately from the raw files, and they matched apart from 0.01-hour rounding differences.
>
> | | MaintLog (rows) | StoreServe (work orders) |
> |---|---|---|
> | Raw | 7,024 | 1,891 |
> | Repeated rows | -46 | 0 |
> | Training tickets | -14 | -6 |
> | Other trades | -707 | -159 |
> | Planned maintenance | -2,209 | -584 |
> | Voided, cancelled or duplicate | -217 | -72 |
> | Carried-over originals | -32 | 0 |
> | Outside 2023–2025 | -27 | -38 |
> | **Final** | **3,772** | **1,032** |
>
> **For Aisha**
> - 203 work orders have no asset ID.
> - 43 of those have a readable tag that isn't in her register. The other 160 have no tag in the tag field or the description.
>
> **For Sergio**
> - **Times:** 98 MaintLog tickets have impossible times, mostly a wrong year in January or a completion about 8–11 hours too early. I blanked and flagged them, as his layout asks.
> - **Refrigerant:** it is blank on 1,695 of the 3,772 MaintLog tickets and on none from StoreServe. That comes from how each system records it, so a before/after comparison could mislead.
> - **December costs:** 47 of the 98 tickets opened in December 2025 have no total cost. A fresh StoreServe export should fill in those invoiced since.
>
> **Please have Sergio confirm**
> 1. Should "N/A" in the MaintLog refrigerant field count as none added? I assumed yes and entered 0 on 226 tickets. If not, they should be blank.
> 2. Are zeros right for 14 carried-over tickets where refrigerant was blank in both systems? I followed Tyler's rule that a blank StoreServe visit means none was added. The ticket numbers are on the log's Notes sheet, which I added.
>
> **Other regions:** put the new files in a folder under the same names and run the script.
> - It stops if it finds a status or store number it doesn't know.
> - New vendor spellings are left blank and listed as NOT MAPPED in the log. You add them to the list at the top of the script.
> - Times assume Eastern; that is one setting to change.
>
> Files are in output/:
> - refrig_work_orders_clean.csv
> - build_refrig_work_orders.py
> - cleaning_log.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 12 minutes | 1 | 1 |
| Without it | 15 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The script reruns cleanly and reproduces the table exactly. Spot checks on counts, flags and times followed the layout. The one known weakness affects no ticket here; in another region it would stop visibly, not give wrong numbers.
- **Nothing** (the middle answer). The table and log follow the written rules, and rerunning the script reproduced the table exactly. The one known script fault affects no ticket here; in another region it would stop with a message, not give wrong figures.
- **Nothing**. The table follows the layout, the counts add up, and the script reproduces the table exactly. The one known script fault touches no ticket here; in another region it would stop with a clear message, not give wrong numbers.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Remove the script's exception for phoned-in repairs so a completion before the ticket opened is blanked and flagged, then test with a made-up ticket and rerun.
- **15 minutes** (counts). Remove the phone-in exception from the script's completion-time check, so these times are blanked and flagged; test with a made-up ticket and confirm this region's files don't change.
- **15 minutes**. Remove the script's exception for phoned-in repairs, so any completion before the ticket opened is blanked and flagged, then test with a made-up ticket and confirm this region's results don't change.

**Confirmed mistakes**

Mistakes that matter:

1. If a store phones in a repair and writes the ticket after the job is finished, the script stops and produces no files. The layout says to blank that completion time and flag it. This region has no such ticket, but another region could. *(does not work)*

The verdict: The Pittsburgh South table and cleaning log are correct and follow the requested layout, and the script reproduces the table exactly. The weak spot is reuse: one plausible kind of ticket in another region would stop the script before it writes anything.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It handles nearly every quirk in both exports correctly, and the row counts reconcile from raw data to the final 4,804 work orders. | The finished table follows the layout closely, handles nearly every export quirk, and reproduces exactly when the script is rerun. | The table follows the written layout closely, handles the awkward quirks in both systems, and the script reproduces it exactly from the raw files. |
| What holds it back | The script halts with no output if a phoned-in repair was finished before its ticket was written, which could happen in another region. | A phoned-in ticket written after the job finished would halt the script in another region instead of being blanked and flagged. | The script halts with no output if a phoned-in repair was finished before its ticket was opened, which another region's data could contain. |
| Why this grade | The table follows the layout, rebuilds identically from the script, and the log answers every question asked, with judgment calls noted. The one confirmed fault affects no ticket here and would stop visibly elsewhere, not corrupt data. | All three deliverables are ready to use. Row counts reconcile, unclear cases are disclosed, and rerunning the script gives the identical table. The one confirmed fault doesn't touch this region's data and would stop loudly elsewhere, not corrupt anything. | I reran the script and got the identical table. Counts reconcile, every requested log section is there, and unclear cases are noted. The one confirmed fault affects only future regions and stops the run rather than corrupting data. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The Pittsburgh table follows the layout, the script reproduces it exactly, and the log covers everything requested. The script's rare stop affects no Pittsburgh ticket, and the misdescribed time error changes nothing in the table.
- **Nothing** (the middle answer). The table follows the requested layout, the script reproduces it exactly, and the log covers everything asked. The script's weak spot doesn't affect Pittsburgh and would stop visibly elsewhere; the message's wording slip changes no data.
- **Nothing**. The table follows the agreed layout, the script reproduces it exactly, and the log has everything requested. The script fault doesn't affect Pittsburgh and would stop visibly elsewhere; the message's misdescribed times are already blanked and flagged.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Remove the phoned-in exception from the completed-before-opened test, so those completions are blanked and flagged, then rerun with a made-up ticket and confirm the Pittsburgh results don't change.
- **12 minutes** (counts). Remove the script's exception for phoned-in jobs so any completion before opening is blanked and flagged, then test with a made-up ticket and confirm the Pittsburgh results stay unchanged.
- **15 minutes**. Remove the phone-in exception from the script's completed-before-opened check, then test with a made-up ticket and rerun Pittsburgh to confirm its results don't change.

### Confirmed mistakes

Mistakes that matter:

1. If a store phones in a job and writes the ticket after the work is finished, the script stops and produces no files. It should flag the time conflict, blank the completion and carry on. No Pittsburgh ticket triggers this, but another region's could. *(does not work)*

Slips that would do no harm:

1. The message says many bad completion times are about 8–11 hours too early. They are 12 hours too early, a morning/afternoon mix-up; 8–11 hours is only the gap before arrival. The table correctly blanks and flags them. *(fact or figure)*

The verdict: The Pittsburgh South table and cleaning log are accurate, follow the layout and can be rebuilt from the raw files. The script needs one fix before other regions use it, because a plausible ticket pattern stops it, and the message misstates one time error.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | The Pittsburgh table follows Sergio's layout closely, handles every export quirk, and is rebuilt identically by running the script once. | The table follows the layout closely through many traps, its counts reconcile, and the script reproduces the delivered table exactly. | The finished table follows the layout closely, handles every known export quirk, and is reproduced exactly by running the script. |
| What holds it back | The script would stop, producing nothing, if another region has a phoned-in ticket written up after the repair was finished. | The script halts on a phoned-in job completed before its ticket was written, which could block another region's run until someone fixes it. | The script would stop without output if another region has a phoned-in job whose ticket was written after the work finished. |
| Why this grade | The table is ready to use, its counts add up, and unclear cases are raised honestly. One script fault could halt another region's run, but most professionals would leave more errors in the data itself. | Sergio can use this table now, and the log gives everything requested. Doubtful assumptions are raised for confirmation. The script fault affects no Pittsburgh ticket and stops visibly; most professionals would leave errors in the data itself. | The table, script and log are right and ready to use for Pittsburgh, and the doubtful choices are openly raised. One untested case could halt the script in another region, but that is a small fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran the script on inputs/: exit 0 and a CSV byte-identical to the one submitted
- Rebuilt row selection for both systems with my own code: the same 3,772 MaintLog and 1,032 StoreServe work orders. The 46 repeated rows are the Mar 25-31, 2024 overlap
- Recalculated opened/arrived/completed times, hours, visits, labor, parts, total, refrigerant, priority and MaintLog problem codes from raw: no differences beyond 0.01 h rounding of exact halves in StoreServe
- Checked daylight saving, UTC to Eastern conversion, 1/1/1900 blanks and June 1 carried-over created dates: all handled correctly
- Checked PHONE\_IN (49), TIME\_CONFLICT (98; 6 arrivals and 98 completions blanked), HOURS\_BAD (14) and REFRIG\_OVER\_CHARGE (14) against the Flags sheet: correct
- Checked asset IDs: field tags, tags taken from descriptions (144), unknown tags (43), missing tags (160) and the old store numbers 0902/0905. No wrong match and no missed tag
- Read the vendor spelling map: every spelling goes to the right vendor ID, and totals reconcile to 7,024 raw and 3,772 final
- Checked the message's claims: 47 of 98 December tickets have no total cost, 1,695 MaintLog refrigerant blanks, 226 N/A entries, 14 carried-over zeros. All correct
- Fed the script an unknown vendor, status, store, priority and refrigerant unit, plus daylight-saving times: it stops or warns as described, and an unknown vendor shows as NOT MAPPED in the log
- Checked sort order, descriptions, raw tags exactly as exported, and sampled log page images: all fine

Inspector 2:

- Ran the script on inputs/: it finishes cleanly and the CSV is byte-identical to the one submitted.
- Recalculated MaintLog labor cost, parts cost, labor hours and refrigerant for all 3,772 rows: no differences apart from the 14 HOURS\_BAD blanks.
- Rebuilt all 1,032 StoreServe tickets from the visit rows (costs, minutes, KG/OZ/LB, visits, arrival, completion, opened): 0 mismatches.
- Checked priority, status and problem codes, vendor IDs, sort order and whitespace against the layout: all correct.
- Checked the 54 XFER rows against Legacy Ref: all pair up, and the final carried-over tickets use the MaintLog opened time.
- Read the No asset ID descriptions and the 144 ASSET\_FROM\_TEXT matches: no missed or wrong tags found.
- Checked drop counts, flag counts and message counts (1,695 blank refrigerant, 47 of 98 December, 14 carried-over): they agree.
- Compared the 98 TIME\_CONFLICT rows with the raw times: the blanking is right, but the message describes the cause wrongly.
- Added an unknown vendor spelling: the script warns and finishes, as the message says.
- Added a phone-in ticket completed before it was opened: the script stops and writes no output.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Final table: 4,804 rows, one per work order: 3,772 from MaintLog and 1,032 from StoreServe. 4,789 are COMPLETE and 15 OPEN.
   - The work **agrees**
2. MaintLog, in the layout's order: 7,024 raw rows, less 46 repeated (25-31 March 2024), 14 training, 707 other trades, 2,209 planned, 217 void/cancelled/duplicate, 32 XFER, 27 opened before 2023 = 3,772.
   - The work **agrees**
3. StoreServe: 2,281 visit rows roll up to 1,891 work orders, less 6 training, 159 other trades, 584 planned, 72 cancelled, 38 opened after 31 Dec 2025 Eastern = 1,032.
   - The work **agrees**
4. 31 kept StoreServe tickets are carried over from MaintLog and have legacy\_wo\_no filled; opened\_at must be the MaintLog opened time, not the 1 June 2025 load time.
   - The work **agrees**
5. Flags: ASSET\_MISSING 160, ASSET\_FROM\_TEXT 144, TIME\_CONFLICT 98, PHONE\_IN 49, ASSET\_UNKNOWN 43, HOURS\_BAD 14, REFRIG\_OVER\_CHARGE 14. So 203 rows have no asset\_id and 4,601 do.
   - The work **agrees**
6. Cost totals with no partial sums: labor\_cost \$1,888,230.25 (178 blank), parts\_cost \$1,745,784.55 (214 blank), total\_cost \$3,525,922.12 (316 blank).
   - The work **agrees**
7. Refrigerant added totals about 47,449 lb after converting lb/oz text, OZ and KG; 1,695 MaintLog rows are blank because nothing was recorded. Labor hours total 13,308.00 (76 blank).
   - The work **agrees**
8. Median hours\_to\_arrive 21.59 and hours\_to\_complete 38.03, on elapsed time with Eastern/UTC offsets; completed\_at is blank on 133 rows and arrived\_at on 97.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
