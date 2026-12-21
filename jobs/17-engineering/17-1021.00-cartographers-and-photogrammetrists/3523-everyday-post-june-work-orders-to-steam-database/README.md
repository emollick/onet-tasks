# Post June work orders to steam database

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Cartographers and Photogrammetrists](../README.md) › everyday assignment for O\*NET task 3523

> **O\*NET task:** Build and update digital databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a district steam utility's GIS network database with nine closed June work orders, using closeout forms, survey points and the company's posting standard. |
|:---|:---|
| Employer (invented) | Riverbend District Energy Company, Detroit, MI |
| To hand over | Updated GeoPackage database |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Ama Daniels, GIS Analyst  
> **From:** Samantha Watkins, GIS & Records Manager  
> **Date:** Monday, July 6, 2026  
> **Re:** June steam postings
>
> Ama,
>
> Please post the June work orders to the steam network database. Mei sent over nine closeouts, and the survey points are in.
>
> Start from the May 31 GeoPackage and give me back the June 30 one, `RDE_SteamNetwork_2026-06-30.gpkg`. Same tables, same fields. Post everything in the packet, and bring the edit log, the ID sequence and the release log up to date with it. Follow GIS-STD-03. Run the section 5 checks before you send it. Leave `released_by` blank, I'll fill it in.
>
> I need it by end of day Thursday, July 9. Rosa Porter loads it into the hydraulic model Friday morning, and the locators switch to it the same day. Her import stops on any main that doesn't connect, and she'll be using the new Congress and Griswold mains right away.
>
> Just the GeoPackage, no write-up.
>
> Files:
>
> - `RDE_SteamNetwork_2026-05-31.gpkg`: last release
> - `WO_Closeout_Packet_June2026.pdf`: nine closeout forms with sketches
> - `HillGeomatics_26-044_June2026_points.csv`: survey points
> - `GIS-STD-03_Posting_Standard_rev4.docx`: posting standard
>
> Samantha

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GIS-STD-03\_Posting\_Standard\_rev4.docx](inputs/GIS-STD-03_Posting_Standard_rev4.docx) · Word document, 40 KB
- [HillGeomatics\_26-044\_June2026\_points.csv](inputs/HillGeomatics_26-044_June2026_points.csv) · CSV table, 3 KB
- [RDE\_SteamNetwork\_2026-05-31.gpkg](inputs/RDE_SteamNetwork_2026-05-31.gpkg) · map data, 112 KB
- [WO\_Closeout\_Packet\_June2026.pdf](inputs/WO_Closeout_Packet_June2026.pdf) · PDF, 65 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RDE\_SteamNetwork\_2026-06-30.gpkg](output/RDE_SteamNetwork_2026-06-30.gpkg) · map data, 124 KB

Covering note. The graders had it too.

> Samantha,
>
> The June 30 GeoPackage is ready: `output/RDE_SteamNetwork_2026-06-30.gpkg`. All nine work orders are posted. The edit log (log_id 1405 to 1453), ID sequence and release log are up to date, and `released_by` is blank for you.
>
> The section 5 checks all pass. Every active main, including the new Congress and Griswold mains, ends exactly on an active structure.
>
> | Active records | May 31 | Added | Retired | June 30 |
> |---|---|---|---|---|
> | Structures | 40 | 3 | 1 | 42 |
> | Mains | 48 | 4 | 2 | 50 |
> | Valves | 56 | 6 | 4 | 58 |
> | Services | 55 | 2 | 2 | 55 |
> | Main length, ft | 15,081.6 | | | 15,040.0 |
>
> **New IDs**
>
> | Work order | Structure | Mains | Valves | Service |
> |---|---|---|---|---|
> | 26-0318 Congress | MH-236 | SM-0353, SM-0354 | V-0660 to V-0662 | |
> | 26-0327 MH-114 | | | V-0663 (Mei's crew is waiting on this number for the tag) | |
> | 26-0334 Halyard Center | | | | SV-1163 |
> | 26-0346 Fort | MH-237 | SM-0355 (downstream part of SM-0314) | V-0664 | |
> | 26-0359 Griswold | MH-238 | SM-0356 | V-0665 | SV-1164 |
>
> **For Rosa before Friday's load:** V-0657 is now normally closed, and V-0637 at MH-125 already was. MH-231 and Bagley Suites (SV-1152) are therefore fed only from MH-125, against the drawn direction of SM-0351. No work order asked for that main to be reversed, so I left it as drawn.
>
> **Judgment calls**
> - **Posting date:** `edit_date` is July 6, 2026, the date of your memo, on everything I posted. If you want a different posting date, it has to change in both the records and the edit log.
> - **MH-108:** Position and rim come from the survey. The form gives no floor depth, so the floor elevation stays at 582.1.
> - **Taps near MH-108 and MH-237:** SV-1114, SV-1116, SV-1117 and SV-1153 were re-snapped because their mains' lines changed (3.5f). SV-1154 only needed a new tap measurement. No taps were moved in the field.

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

- **Nothing**. All nine work orders are posted correctly. Every active pipe connects, lengths and positions match the survey and forms, and the log, numbering and totals agree. Only the manager's sign-off is blank, as she asked.
- **Nothing** (counts). All nine work orders are posted correctly. Every main connects, positions match the survey, lengths and counts agree, and the change log is complete. The database can be loaded Friday; only the manager's own sign-off remains, as she asked.
- **Nothing**. All nine work orders are posted correctly. Pipes, valves and services connect, lengths and counts agree, and the edit log, number sequence and release log are up to date. The manager only signs it off, as planned.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All nine June work orders are posted correctly: every main connects, lengths and service taps match the drawn lines, and the edit log, ID numbers and release totals reconcile. No mistakes were found, and the database is ready to load.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | about the same | better |
| What it does best | All nine work orders are posted exactly to the standard, including easily missed knock-on changes to taps, valves and lengths around moved or split mains. | All nine work orders are posted correctly, including knock-on changes to taps, valves and lengths, and every active main connects exactly. | All nine work orders are posted correctly, including knock-on changes to taps, lengths and valves, and every active main connects exactly. |
| What holds it back | nothing | nothing | nothing |
| Why this grade | My own checks found every new main connects, lengths and taps match the drawn lines, and counts and logs reconcile. Most professionals would slip somewhere in about fifty linked edits; this can be loaded Friday as is. | I rechecked connections, lengths, tap distances, counts and logs, and found no errors. It also catches side effects many experienced analysts miss, such as services shifting when a manhole moves. It can be loaded Friday as is. | My own re-run of the connection, length, tap and count checks found no errors. The hard cases were handled to the standard, the log is complete, and the file can be loaded Friday without rework. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All nine work orders are posted correctly, every active main joins an active manhole, and the lengths, log, number sequence and totals agree. It can be signed off and loaded as it stands.
- **Nothing** (counts). All nine work orders are posted correctly. Pipes, valves and customer connections join exactly, lengths and counts agree, and the logs are complete. Only the manager's own sign-off is blank, as she asked.
- **Nothing**. All nine work orders are posted correctly. Every pipe connects, the lengths, counts and logs agree with the source forms and survey, and the sign-off box is blank as asked. It can be loaded as it is.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All nine June work orders are posted correctly: new pipes connect exactly, positions match the survey, and the logs and totals reconcile. The steam network file is ready to load, and no mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | All nine work orders are posted exactly to the standard, with connected geometry, recalculated taps and lengths, and a log that reconciles. | All nine work orders are posted exactly to the standard, including easily missed knock-on changes to service taps when mains were split or moved. | All nine work orders are posted exactly to the standard, including easily missed knock-on changes to taps, valves and lengths after mains moved. |
| What holds it back | The cover message is longer than needed, and its mention of valve V-0637 is slightly confusing. | The covering message runs longer than a request for "no write-up" needed, and all edits carry the memo date as an assumed posting date. | The covering message is longer than the manager wanted, and its valve note for Rosa is compressed and takes some working out. |
| Why this grade | My checks found every main connected, every measurement matching its line and all totals agreeing. It caught small knock-on updates many would miss and warned the modeler about a closed valve changing the feed. | My own checks found every pipe connected, and all lengths, taps, counts and logs agreeing. It caught subtle follow-on updates most people would miss at least one of, and warned the modeller about a changed flow path. | I rechecked connections, lengths, taps, counts and logs, and everything agreed. The file can be loaded Friday as is. Most professionals would miss at least one small follow-on update in a job this detailed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Schema, tables, fields, spatial reference, application\_id, integrity check, geometry headers, envelopes and layer extents: same as the May file or correct for June
- Record-by-record comparison of May 31 and June 30: only records the nine work orders affect have changed, and nothing was deleted
- New structures MH-236, MH-237 and MH-238: positions and rims match the MHC shots, and floors equal rim less depth (580.72, 582.76, 600.09)
- New mains SM-0353, SM-0354 and SM-0356: vertices are the TOP shots in order with gas, water and tap shots left out; ends match structures exactly; lengths 227.1, 155.1 and 291.6 ft agree with the sketches
- SM-0314 split at MH-237: upstream part keeps its ID, SM-0355 keeps the original attributes, V-0618 and SV-1116/SV-1117 moved over, and SV-1115 correctly left alone
- Services: SV-1106, SV-1107 and SV-1108 are at the surveyed taps; SV-1163 tap is at 239.2 ft (357.7 less 118.5); SV-1164 is taken off at MH-238
- MH-108 correction: both mains, both valves and SV-1155 moved with it; taps SV-1114, SV-1153 and SV-1154 recomputed correctly
- Retirements: correct ABN or REM status and in-service dates, with geometry and attributes kept
- Six RIM updates, the SM-0348 size, V-0657 position and SV-1141 name all match the packet
- Section 5 checks rerun in code (unique IDs, codes, references, active connections, snapping, lengths and tap measures): no failures
- Edit log 1405 to 1453: 49 rows, one per changed record, with old and new values matching the data
- ID sequence (239, 357, 666, 1165) and release log (9 work orders; 42, 50, 58 and 55 active; 15,040.0 ft) recomputed and correct; released\_by is blank
- message.md counts, new IDs and the statements about V-0657, V-0637 and SM-0351 checked against the data: true

Inspector 2:

- Schema, tables, fields and file header compared with the May 31 file: identical; street\_centerline and domain\_values untouched; SQLite integrity check ok
- Diffed every record against May 31: 49 records added, updated or retired, matching the 49 new log rows (1405 to 1453), with old and new values correct
- New Congress, Fort and Griswold mains: vertices match MHC and TOP shots in order; ends match structure points exactly; attributes match the forms
- New manholes: position and rim match MHC shots; floors 580.72, 582.76 and 600.09 equal rim less form depth
- SM-0314 split: upstream part keeps its ID, bend vertex kept, attributes, install year and REC carried over, V-0618 moved to SM-0355, taps on the correct side
- SV-1106, SV-1107 and SV-1108: taps match the survey shots; measures 88.3, 183.5 and 76.7 and lengths recompute
- SV-1163 tap: 357.7 less 118.5 = 239.2 ft from MH-122, on the main; vertices match shots 2018 to 2020
- MH-108 move: two mains, two valves and SV-1155 moved with it; nearby taps re-snapped and remeasured correctly
- Retirements: ABN or REM status and retire dates match the forms for all nine retired records
- Cover rims, SM-0348 size, V-0657 position and SV-1141 name all match the forms and RIM shots
- Section 5 checks rerun in code (unique IDs, domain codes, references, active connections, end matches, taps, lengths): no failures
- Release log recomputed: 42 structures, 50 mains, 58 valves, 55 services, 15,040.0 ft; released\_by blank; next numbers 239, 357, 666 and 1165 correct
- Message: counts table, new ID table, valve and feed note and judgment calls checked against the data; they hold

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Release totals for 2026-06-30: 9 work orders posted; active structures 42 (40+3-1), mains 50 (48+4-2), valves 58 (56+6-4), services 55 (55+2-2); active main length about 15,040.0 ft (was 15,081.6). released\_by stays blank.
   - The work **agrees**
2. New IDs in work order order: MH-236 to MH-238, SM-0353 to SM-0356, V-0660 to V-0665, SV-1163 and SV-1164. id\_sequence next\_no becomes 239, 357, 666, 1165.
   - The work **agrees**
3. WO 26-0318: MH-236 at survey point 2008 (rim 592.12, floor 580.72). SM-0353 MH-105 to MH-236, 227.1 ft, and SM-0354 MH-236 to MH-106, 155.1 ft, through the TOP shots. SM-0310 ABN, V-0610 and V-0611 REM, 2026-06-12. Services re-keyed: SV-1106 to SM-0353 at 88.3 ft, SV-1107 to SM-0353 at 183.5, SV-1108 to SM-0354 at 76.7.
   - The work **agrees**
4. WO 26-0346: MH-237 at point 2022 (rim 595.56, floor 582.76) splits SM-0314. SM-0314 keeps MH-112 to MH-237, 203.6 ft; new SM-0355 MH-237 to MH-113, 144.3 ft, keeps 1958 install year and other pipe attributes. V-0618 moves to SM-0355. SV-1116 and SV-1117 move to SM-0355 at 43.4 and 102.5 ft; SV-1115 unchanged.
   - The work **agrees**
5. WO 26-0334: SV-1163 on SM-0325, tap\_meas\_ft 239.2, which is 357.7 less the 118.5 ft tie from MH-123 at the downstream end. Length 58.8 ft through points 2018 to 2020.
   - The work **agrees**
6. WO 26-0359: MH-238 at point 2035 (rim 609.69, floor 600.09); SM-0356 MH-134 to MH-238, 8 in, 291.6 ft; SV-1164 STRUCT on MH-238, 6 in, 56.0 ft, no tap\_meas\_ft.
   - The work **agrees**
7. WO 26-0371: MH-108 moves 11.9 ft to point 2049, rim 592.22, with V-0614, V-0658, SV-1155 (54.4 ft) and the ends of SM-0312 (now 360.5 ft) and SM-0352 (now 384.1 ft). Taps become SV-1114 280.9, SV-1153 110.3, SV-1154 302.0 ft. SM-0348 is 6 in, V-0657 is NC, SV-1141 is Corktown Mutual Building.
   - The work **agrees**
8. Other work orders: 26-0327 retires V-0622 (REM) and adds V-0663, the V-0621 repack is not posted; 26-0341 sets SV-1137 ABN; 26-0352 sets SM-0342 and SV-1146 ABN, MH-147 and V-0645 REM; 26-0363 updates six rims only (MH-121 600.26, MH-122 600.77, MH-123 601.02, MH-224 601.14, MH-124 601.34, MH-125 601.94). The edit log gains 49 rows, one per record per work order.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
