# Plan server storage through June

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › everyday assignment for O\*NET task 18989

> **O\*NET task:** Analyze network data to determine network usage, disk space availability, or server function.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review disk space on every server volume at a Knoxville label printer and list what to clean up, archive and extend so space lasts through June 30. |
|:---|:---|
| Employer (invented) | Holston Label & Carton Co., Knoxville, TN |
| To hand over | Excel workbook and CSV folder move list |
| Time a person needs from scratch | **10 hours** (three estimates: 8, 10, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Holston Label & Carton, #it-storage**  
> Monday, January 12, 2026
>
> **Gary Montgomery** 8:47 AM  
> Morning Alexis! Monthly storage check is yours this time. One twist: no new SAN shelf until the July budget, so whatever we do Thursday night has to carry us through June 30. Use that as the planning date.
>
> **Gary Montgomery** 8:51 AM  
> What I need is one Excel workbook:
> - every volume: where it is today, level, growth per day, the date it hits 20% free and the date it's full
> - the work list for Thursday's window (1/15, 8 PM): what gets cleaned up, what gets moved, what gets extended and by how much, with the VM disk and datastore
> - each datastore before and after
> - a trend chart for each volume we're touching
>
> I'll approve the change straight from it, so put the why next to each item. Storage standard is in the folder, go by that.
>
> **Patrick Welch** 8:58 AM  
> exports are all in there too. free space readings run through yesterday 6 AM, RVTools is from this morning. the Q4 change log covers the odd jumps
>
> **Patrick Welch** 9:00 AM  
> for the job folders going to ARC01 can you also give me a plain csv? one row per folder: source, destination, size in GB. I'll feed it to robocopy
>
> **Cheryl Perez** 9:06 AM  
> Hi! Prepress is fine with old jobs going to the archive, but please leave everything for Laurel Fork Creamery and Cumberland Nutritionals on E:. We still pull old art for those two all the time. Same for _DieLibrary and _Templates, we use those daily.
>
> **Gary Montgomery** 9:08 AM  
> Works for me. Alexis, workbook and Patrick's csv by noon Wednesday? Thanks!
>
> ---
>
> *In the folder:*
> - `volume_free_space_2025-10-01_to_2026-01-11.csv`
> - `server_inventory.xlsx`
> - `RVTools_export_2026-01-12.xlsx`
> - `top_folders_2026-01-11.csv`
> - `jobs_folder_sizes_2026-01-11.csv`
> - `server_changes_Q4.csv`
> - `IT-STD-07_Server_Storage.docx`

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IT-STD-07\_Server\_Storage.docx](inputs/IT-STD-07_Server_Storage.docx) · Word document, 38 KB
- [RVTools\_export\_2026-01-12.xlsx](inputs/RVTools_export_2026-01-12.xlsx) · Excel workbook, 10 KB
- [jobs\_folder\_sizes\_2026-01-11.csv](inputs/jobs_folder_sizes_2026-01-11.csv) · CSV table, 25 KB
- [server\_changes\_Q4.csv](inputs/server_changes_Q4.csv) · CSV table, 2 KB
- [server\_inventory.xlsx](inputs/server_inventory.xlsx) · Excel workbook, 8 KB
- [top\_folders\_2026-01-11.csv](inputs/top_folders_2026-01-11.csv) · CSV table, 2 KB
- [volume\_free\_space\_2025-10-01\_to\_2026-01-11.csv](inputs/volume_free_space_2025-10-01_to_2026-01-11.csv) · CSV table, 190 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [job\_folders\_to\_ARC01\_2026-01-15.csv](output/job_folders_to_ARC01_2026-01-15.csv) · CSV table, 16 KB
- [Storage\_Review\_2026-01.xlsx](output/Storage_Review_2026-01.xlsx) · Excel workbook, 199 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> I've built the storage review workbook for Gary and the robocopy CSV for Patrick. With Thursday's list done, every volume except SQL01's pre-sized TempDB stays at 20% free or better through June 30. Both datastores stay above 15%.
>
> **Clean up**
> - **ERP01 D:** set PressTrack logging back to normal, then delete 79 GB of trace logs.
> - **WEB01 C:** delete 23 GB of old IIS logs.
> - **WSUS01 D:** run the January clean-up, which should free about 106 GB.
>
> **Move:** 166 old job folders, 1,712 GB, from FS01 E: to ARC01. Everything Cheryl asked to keep stays on E:.
>
> **Extend**
>
> | Volume | Add | Datastore |
> |---|---|---|
> | RDS01 C: (delete the January 8 snapshot first) | 40 GB | DS-GOLD01 |
> | SQL01 D: | 50 GB | DS-GOLD01 |
> | SQL01 B: | 200 GB | DS-SILVER01 |
> | FS01 D: | 350 GB | DS-SILVER01 |
> | FS01 E: | 350 GB | DS-SILVER01 |
>
> DS-GOLD01 goes from 28.1% to 25.4% free, and DS-SILVER01 from 22.1% to 17.3%.
>
> **What Gary should know before approving**
> - **PressTrack can't wait.** ERP01 D: fills about January 31. The vendor case closed December 19, but the trace logs are still growing as they did under Verbose. Do this step even if Thursday slips.
> - **The folder copy will run past Thursday night.** At the pace of the Tri-Cities copy, it takes about eight nights. E: sits near 13% free until the source folders are removed.
> - **There is little slack after June 30.** FS01 D: and E:, RDS01 C: and SQL01 B: all drop below 20% again in July, the first on July 4.
> - **WSUS needs its April clean-up too.** If it's missed, WSUS01 D: drops below 20% in early May.
>
> **Questions to settle before Thursday**
> 1. Is Cheryl fine with the old Tri-Cities jobs moving? She didn't mention them, so I included them (54 folders, 521 GB). If they stay, E: needs 1,000 GB and DS-SILVER01 ends at 13.7%, below the standard.
> 2. Is ARC01 backed up? Nothing in the folder says. It will hold the only live copy once the sources are removed.
> 3. Can Patrick confirm the RDS01 snapshot is safe to delete?
>
> **For Patrick:** some folder names contain spaces, `&` or apostrophes, so quote the paths in the robocopy script.
>
> The change number, approval and date boxes on the Work List sheet are blank for Gary.
>
> Files are in output/:
> - Storage_Review_2026-01.xlsx
> - job_folders_to_ARC01_2026-01-15.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The work list follows the storage standard, the folder list matches the exports and honours Prepress's exceptions, and the datastore sums hold. The headline is slightly too broad, but the exceptions are explained nearby and change no decision.
- **Nothing** (counts). The disk sizes, dates, moves and folder list match the source files and company standard. The opening line slightly overstates things, but the same page explains the temporary shortfall, so the manager's approval would not change.
- **Nothing**. The sizes, dates and folder list agree with the source files and the company standard. The opening sentence is slightly too broad, but the same page explains the slow copy, so the approval decision would not change.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The headline says every volume stays at least 20% free from Thursday through June 30. The job-files drive stays near 13% until the roughly eight-night copy finishes, and a deliberately pre-filled database drive stays at 11.9%. Both are explained elsewhere in the workbook. *(wording)*

The verdict: The workbook and folder list are accurate and ready to approve from: growth rates, disk extensions, storage totals and all 166 folders to archive match the source files. The only flaw is a headline that slightly overstates how soon every drive has enough free space.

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
| What it does best | Every cleanup, move and extension follows the storage standard, carries its reason and pre-checks, and avoids the traps in the data. | Every item on Thursday's list follows the storage standard, with correct sizes, disk, datastore, reason and pre-check, so Gary can approve straight from it. | It follows the storage standard through every trap and gives an ordered, sized work list with reasons the manager can approve directly. |
| What holds it back | The headline says every volume stays 20% free, though the jobs drive sits near 13% until the roughly eight-night copy finishes. | The headline says every volume stays at 20% free, though the job drive sits near 13% until the week-long copy finishes. | The headline claims every drive stays 20% free, though the jobs drive sits near 13% until the week-long copy finishes. |
| Why this grade | The manager can approve the change straight from it. Sizes, dates and the 166-folder list hold up, one-off jumps are handled properly, and real risks are flagged. Most professionals would miss at least one of these. | It avoids the traps in the data, such as backup peaks, one-time copies, leftover logging and a blocking snapshot. The archive list matches the rules exactly, and it warns of real risks. Most professionals would miss something here. | Every item requested is there and the sums hold. My own check of the 166-folder list matched exactly. It also warns about the slow copy, archive backups and Tri-Cities jobs, which many professionals would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The sizes, dates, folder list and datastore figures match the source files and the storage standard. The headline overlooks one deliberately full drive, but the message and volume table explain it and no decision changes.
- **Nothing** (counts). The work list, sizes, datastore figures and folder list follow the company standard and agree with the exports. The headline overlooks one deliberately filled drive, but the volume table and message explain it, and no decision changes.
- **Nothing**. The sizes, dates, folder list and storage totals agree with the source files and the company standard. The headline's missing exception for one deliberately full drive is explained in the message and the volume table, and changes no decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Summary headline says every volume stays at least 20% free and only three are below that now. SQL01's temporary-database drive is at 11.9% and stays there. It is filled on purpose and needs no action, but the headline should have excepted it. *(wording)*

The verdict: The workbook and folder list are accurate and ready to approve from: the clean-ups, moves, disk extensions and storage totals all match the source files and the company standard. The only slip is a headline that forgets one deliberately full drive.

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
| What it does best | It applies the storage standard correctly throughout, catching the runaway trace logs, the snapshot blocker, the weekly backup peaks and the one-time copy. | It applies the storage standard correctly to every volume and gives an ordered, reasoned work list Gary can approve directly. | The work list gives each step's disk, datastore, size, reason and pre-check, with correct sizing that keeps both datastores within the standard. |
| What holds it back | The Summary headline says every volume stays above 20% free, overlooking the temporary-database drive that sits at 11.9% by design. | The Summary headline says every volume stays above 20% free, overlooking SQL01's temporary-database drive, which is deliberately filled. | The Summary headline says every volume stays at 20% free, overlooking the pre-sized TempDB drive; the Volumes sheet is also dense. |
| Why this grade | The manager can approve straight from it: sizes, dates and the folder list check out, each step has a reason and a precaution, and real risks are flagged. The only slip is one harmless overstatement in a headline. | Every requested item is there and the figures hold up. It catches the logging left on, the snapshot blocking a disk extension and the multi-night copy. The one slip is a loosely worded headline that changes no action. | It handles the awkward cases correctly, including one-time copies, weekly peaks, runaway logs and excluded customers. The manager can approve straight from it, and it warns about copy time, backups and the tight July margin. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the archive list from the jobs export (newest file before 1/11/2024, less Cheryl's exclusions): 166 folders, 1,711.99 GB, exact match to the CSV and the Archive Folders sheet, with paths and sizes all correct
- Checked all 29 live volumes' daily used figures against the free-space export: no differences
- Recalculated 90-day growth, with the Tri-Cities copy, FS00 copy and Verbose period left out: matches
- Recalculated sample 20%-free and full dates for every volume on the list: match
- Recalculated the extensions under section 8 (RDS01 C: 40, SQL01 D: 50, SQL01 B: 200, FS01 D: 350, FS01 E: 350 GB): match
- Checked VM disk numbers and datastores against the inventory and RVTools: correct
- Recalculated datastores before and after, including the snapshot: GOLD 28.1% to 25.4%, SILVER 22.1% to 17.3%: correct
- Checked the what-ifs (Tri-Cities stays: 1,000 GB and 13.7%; no move: 2,500 GB; ARC01 28.5%): correct
- Checked the clean-up items against sections 5 and 6 of the standard and the change log: allowed, and in the right order
- Recalculated the workbook in LibreOffice: no errors and no changed values
- Looked at the Summary, Volumes, Work List, Datastores and chart page images: charts for all 8 volumes plus ARC01, readable and matching the data

Inspector 2:

- Daily Used sheet checked against the free-space export: 2,929 volume-day values compared, no mismatches
- Growth, 20% dates and full dates reworked for all 29 live volumes: one-time copies, ERP01's Verbose period and the SQL01 B:, WSUS01 D: and RIP01 D: peaks are handled as the standard says, and the results match
- Extension sizes reworked with projected used ÷ 0.80 and the rounding rule: 40, 50, 200, 350 and 350 GB all correct
- Job folders re-selected from the export (newest file before 1/11/2024, less Cheryl's exclusions): 166 folders, 1,711.99 GB, the same set as the csv and the Archive Folders sheet
- Csv sources, destinations and sizes checked row by row: every path follows the standard and every size matches the export
- Datastores reworked from RVTools in MiB/1024: GOLD 28.1% to 25.4% and SILVER 22.1% to 17.3%, both correct
- Tri-Cities-stays case reworked: 1,000 GB for E: and DS-SILVER01 at 13.7%, correct
- VM disk numbers and datastores on the work list checked against vDisk and the inventory: all match, including SQL01 B: on SILVER
- Workbook recalculated in LibreOffice: no differences from the saved values and no errors
- All nine trend charts rendered and viewed: readable, with the right data series and one for every touched volume
- Summary headline compared with the Volumes sheet: it overlooks SQL01 T:

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. FS01 E: (Jobs) is Critical: 7,420 of 8,192 GB used, 9.4% free. Growth is about 6.5 GB/day once the one-time 638 GB Tri-Cities copy (Nov 18-21) is taken out. At that rate it is full about May 9-10, 2026 if nothing is done.
   - The work **agrees**
2. Job folders to archive: 166 year folders, 1,712 GB (newest file before January 11, 2024), of which 54 folders and 521 GB are under \_TriCities. Nine further old folders (281 GB) stay because they belong to Laurel Fork Creamery, Cumberland Nutritionals, \_DieLibrary or \_Templates. The CSV has these 166 rows, with destinations under \\HLC-ARC01\JobArchive. ARC01 stays at about 29% free.
   - The work **agrees**
3. FS01 E: still needs an extension after archiving: (7,420 - 1,712 + 6.5 x 170) / 0.80 = about 8,516 GB, so +350 GB on Hard disk 3, DS-SILVER01. Archiving alone is not enough. A slightly lower growth fit (under about 6.35 GB/day) rounds to +300 GB, which is acceptable if shown.
   - The work **agrees**
4. Other extensions: FS01 D: +350 GB (1.9 GB/day, hits 20% free about Feb 13; Hard disk 2, SILVER); SQL01 B: +200 GB (weekly peak 785 GB, peak growth 1.0 GB/day; Hard disk 5, SILVER); SQL01 D: +50 GB (0.35 GB/day, hits 20% free about May 2; Hard disk 2, GOLD); RDS01 C: +40 GB (0.22 GB/day, hits 20% free about Feb 20; Hard disk 1, GOLD). The RDS01 snapshot from January 8 must be deleted first.
   - The work **agrees**
5. Clean-up only, no extension: ERP01 D: (17.3% free) has grown about 2.4-2.6 GB/day since verbose trace logging was turned on December 9 for case 48127, closed December 19. Reset logging and delete the 79 GB in Logs\Trace; underlying growth is 0.2 GB/day, leaving about 32% free on June 30. WEB01 C: (17% free): delete 22.6 GB of IIS logs older than 90 days, leaving about 28% free on June 30.
   - The work **agrees**
6. WSUS01 D: peaks at 392 GB (23.4% free), level with the October peak of 396 GB, so it needs only the quarterly clean-up due in January. FS02 D: needs nothing (about 23% free on June 30; the November 15 extension is not growth). SQL01 L: and T: are pre-sized and need nothing. FS00 is retired and is left out or marked retired.
   - The work **agrees**
7. Datastores after the round: DS-SILVER01 goes from 4,083 GB free (22.1%) to 3,183 GB (17.3%) after +900 GB. DS-GOLD01 goes from 863 GB free (28.1%) to about 773 GB (25.2%) after +90 GB, or 781 GB (25.4%) once the 7 GB snapshot is gone. Both stay above the 15% minimum. Without archiving, FS01 E: alone would need about 2,500 GB and break the SILVER minimum.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
