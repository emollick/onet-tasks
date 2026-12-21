# Tie lidar tree detections to line spans

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 18258 of [Remote Sensing Scientists and Technologists](../../../jobs/19-science/19-2099.01-remote-sensing-scientists-and-technologists/README.md)

> **O\*NET task:** Integrate other geospatial data sources into projects.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/19-science/19-2099.01-remote-sensing-scientists-and-technologists/18258-everyday-integrate-roof-survey-with-client-and-city/README.md).

| What was asked | Combine a lidar vendor's tree detections with an electric co-op's line map, land ownership, streams, nests and trim log to produce a tree crew work list. |
|:---|:---|
| Employer (invented) | Garnet Range Electric Cooperative, Missoula, MT |
| To hand over | Excel workbook (work list and owner notices) and GeoPackage map layers |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 12) |
| Left for a person after the AI | **60 minutes**, so 91.7% of a person's time is saved (three judges: 60 minutes, 60 minutes, 65 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **#veg-lidar** · Monday, September 21, 2026
>
> **Deborah Kowalski** 8:47 AM  
> morning, in the budget thing till noon so typing fast. Lochsa's lidar for 41 and 42 is in and it's just trees and coordinates, no spans, no owners. can't hand that to a tree crew
>
> **Deborah Kowalski** 8:49 AM  
> need it tied to our spans, who owns the ground under each tree, and the creek and nest restrictions. bid walk with the tree contractors is Thursday 7:30
>
> **Deborah Kowalski** 8:50 AM  
> Billy's crew has been hitting spots since the flight, so take off whatever they've finished. his trim log is in the folder
>
> **Deborah Kowalski** 10:31 AM  
> ok between meetings. what I need back:
>
> 1. Excel workbook, two tabs. "Work List" for the walk and "Notices" for the owner letters. Omar is mailing from that second tab so addresses have to be right. Jean takes the agencies
> 2. GeoPackage with the trees and the spans so it drops straight onto the staking map
>
> priorities, columns, all of that is in VM-12. follow rev 4, it's the current one
>
> **Deborah Kowalski** 10:33 AM  
> Work List tab gets printed on 11x17 landscape and handed out, so make it readable in a truck. contractors see that tab so no nest locations on it
>
> **Deborah Kowalski** 10:34 AM  
> folder has: staking export from Friday, Lochsa's csv and their report, state cadastral + public lands for the township, NHD streams, the raptor list, trim log, VM-12
>
> **Deborah Kowalski** 10:36 AM  
> also post me the tree counts by priority for each feeder when you drop the files, one line each is fine. I have to put a number in the budget. Wednesday noon please so I can look before the walk. thx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GRE\_staking\_export\_F41\_F42.gpkg](inputs/GRE_staking_export_F41_F42.gpkg) · map data, 240 KB
- [Lochsa\_GR26-118\_delivery\_report.pdf](inputs/Lochsa_GR26-118_delivery_report.pdf) · PDF, 95 KB
- [Lochsa\_GR26-118\_veg\_detections.csv](inputs/Lochsa_GR26-118_veg_detections.csv) · CSV table, 33 KB
- [MSL\_cadastral\_publiclands\_T13N\_R16W.gpkg](inputs/MSL_cadastral_publiclands_T13N_R16W.gpkg) · map data, 244 KB
- [NHDFlowline\_Union\_Creek.geojson](inputs/NHDFlowline_Union_Creek.geojson) · map data, 56 KB
- [VM-12\_Tree\_Work\_Lists\_rev4.docx](inputs/VM-12_Tree_Work_Lists_rev4.docx) · Word document, 38 KB
- [raptor\_nest\_list\_2026.xlsx](inputs/raptor_nest_list_2026.xlsx) · Excel workbook, 6 KB
- [trim\_log\_2026.xlsx](inputs/trim_log_2026.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GRE\_F41\_F42\_Tree\_Work.gpkg](output/GRE_F41_F42_Tree_Work.gpkg) · map data, 292 KB
- [GRE\_F41\_F42\_Tree\_Work\_List.xlsx](output/GRE_F41_F42_Tree_Work_List.xlsx) · Excel workbook, 20 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Deborah, the workbook and the GeoPackage are done, following VM-12 rev 4.
>
> **Listed trees by feeder**
> - Feeder 41: P1 9, P2 34, P3 50, H 50 (143 total)
> - Feeder 42: P1 9, P2 22, P3 58, H 21 (110 total)
>
> Lochsa accepted 408 trees. 253 are listed, 112 are clear, and 43 came off because Billy finished those spans after the flight.
>
> **Please decide before you set the budget number**
> 1. **Do tall trees just past P3 count as hazards?** 59 of the clear trees look tall enough to hit the wire if they fell. Lochsa coded them grow-in because they stand within 5 m. VM-12's table says not listed, but its hazard paragraph could be read to include them. I left them off. Adding them takes H to 93 on 41 and 37 on 42. I estimated wire height, so it's a screening number. On the map they are `FALL_CHK` = Y.
> 2. **Did Billy drop the hazard trees on 41-1015 to 41-1018?** The log says Done, so they're off the list, but his note says "all side trim". The survey had four hazard trees there, three on 41-1016 and one on 41-1017. If they're still standing, 41 goes up by four.
>
> **Worth knowing**
> - **41-1128:** this span is Partial, so it stays on in full. Billy already got "the two worst", so 41 may be two high.
> - **41-1010, 42-1280 and 42-1286:** these were marked Done before the flight, but the survey still found eight trees that list. They stay on.
> - **41-1130 (in-house only):** this span was worked August 4. One of its trees is within 300 ft of an active osprey nest, and that window runs to August 31. You may want to check it with whoever keeps the raptor list.
> - **42-1249:** it has no STREAM flag, but three listed trees are 69 to 84 ft from the mapped creek line. Check the actual bank on the walk.
>
> **Notices**
> - **Omar:** 24 owner letters, with addresses exactly as they appear in the state cadastral. I couldn't check them against anything else. Sheep Flats Grazing is spelled two ways there with the same PO box, so it gets one letter. He should leave the three shaded agency rows out of the mail merge.
> - **Jean:** BLM 19 trees, DNRC 24, USFS 24.
> - **No notice:** 41 listed trees are in road right-of-way.
>
> **For the walk**
> - Print only the Work List tab for contractors: five 11x17 pages, with 42 starting on a new page. It has no nest locations.
> - I put the STREAM, EAGLE and OSPREY work rules in the page footer so contractors can bid them. The distances are left out.
>
> Files are in output/:
> - GRE_F41_F42_Tree_Work_List.xlsx
> - GRE_F41_F42_Tree_Work.gpkg

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 60 minutes | 1 | 0 |
| Without it | 65 minutes | 3 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. Spans, owners and finished work check out, but 59 trees that could fall on the line are marked clear. The co-op's rules require them listed, so the bid walk, one owner's letter and the budget would be wrong.
  - Mark the 59 omitted trees, tall enough to hit the line, as hazards, then update the work list rows and counts, owner notices (adding Dufresne Revocable Trust) and both map layers. (50 minutes)
  - Add up the corrected tree counts by priority for each feeder and send them as two short lines for the budget. (5 minutes)
- **65 minutes** (counts). Locations, owners and addresses check out and the list prints well. But 59 trees that could hit the line are marked clear, so contractors would miss them, one owner gets no letter, and the budget counts are missing.
  - Mark the 59 omitted trees that could fall on the line as hazards, then update the work list, owner notices (adding Dufresne Revocable Trust) and both map layers. (60 minutes)
  - Count the trees by priority for each feeder from the corrected list and send the manager those two lines for her budget. (5 minutes)
- **85 minutes**. Clearances, spans, owners and addresses look sound, but 59 trees that could fall on the line are marked clear. Contractors would bid short, one owner would get no letter, and the budget counts are missing.
  - Add the 59 omitted trees that could hit the line as hazard trees, then update the work list, owner notices (including Dufresne's missing letter) and both map layers. (75 minutes)
  - Count the corrected trees by priority for each feeder and send the manager the two lines she needs for her budget. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. 59 trees tall enough to hit the line if they fell are marked clear and left off the work list, owner notices and map counts. The co-op's rules say such hazard trees are always listed. One owner, Dufresne Revocable Trust, gets no letter. *(reasoning or advice)*
2. The tree counts by priority for each feeder, requested for the budget, are not in either file. There is no summary or total row, so the manager would have to add up the columns herself. *(missing)*
3. The map file flags the 59 omitted trees in a column called FALL\_CHK, but nothing explains the column or warns that these trees were left off the list. A reader would take them as safe. *(missing)*

The verdict: Span matching, land ownership, mailing addresses, creek and nest restrictions and finished-work removals all check out, and the list prints clearly. But it leaves off 59 trees that could fall on the line, and the budget counts are missing, so it needs correcting before the bid walk.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 3 | **2** | 2 |
| Accuracy | about the same | worse | worse |
| Coverage | worse | worse | worse |
| Judgment | about the same | worse | worse |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Every accepted tree is matched to the right span and parcel, with finished spans removed and a clean, readable 11x17 sheet for the walk. | Trees are placed on the right spans, finished work is removed correctly, and the printed list is clean, readable and gives away no nest locations. | Every tree is tied to the right span and parcel, finished spans are removed correctly, and the printed list is clean and readable. |
| What holds it back | It leaves 59 trees that could fall on the line off the list, with only an unexplained map column hinting at them. | It leaves 59 trees that could fall on the line off the list, marks them clear, and never tells the manager. | It marks 59 trees that could fall on the line as clear, flags them only in an unexplained map column, and never warns anyone. |
| Why this grade | The matching of trees to spans and owners checks out, and the sheets are ready to print. But 59 hazard trees are left off without warning and the budget counts are missing, so it needs a fix. | Mapping, ownership and layout are careful, but nearly half the hazard trees the co-op's rules say must always be listed are missing without warning. The contractor walk, owner letters and budget would all be short. | The matching and layout are sound, but nearly half the hazard trees are missing from the list contractors will bid on. One owner gets no letter, and the budget counts are absent. It needs correcting before Thursday. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. Matching, owners and layout are sound, but 59 trees tall enough to hit the line are missing. The co-op's standard says these are always listed, so the contractors' list, letters and budget count fall short.
  - Add the 59 left-out hazard trees to the printed work list and the map, updating tree counts, priorities, closest and tallest figures, coordinates and restrictions on each affected row. (40 minutes)
  - Update the owner letters tab: add the missed owner with a checked address, and correct the spans, parcels and tree counts for the other owners and agencies affected. (15 minutes)
  - Reissue the tree counts for the budget, with hazard trees at 93 on feeder 41 and 37 on feeder 42. (5 minutes)
- **60 minutes** (counts). Spans, owners, priorities and finished work check out. But the company standard says trees that could strike the line are always listed, and 59 are missing from the contractors' list, though the message openly says so.
  - Add the 59 tall trees that could hit the line as hazards, updating the work list, owner letters, map and budget counts, including six missing spans and one missing owner. (60 minutes)
- **65 minutes**. Spans, owners, addresses and restrictions look sound. But the co-op's standard says trees that could fall on the line are always listed, and 59 are missing, so contractors would bid short and one owner gets no letter.
  - Add the 59 tall trees left off as hazards to the printed work list, the owner notices and the map, including the missed spans and one extra owner letter. (60 minutes)
  - Correct the tree counts posted for the budget: hazards become 93 on Feeder 41 and 37 on Feeder 42, for 312 listed trees in all. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Leaves 59 tall trees just past the clearance limit off the list, though the standard says any tree that could hit the line is always listed as a hazard. Six spans and one owner are missed, and the budget count is 59 low. The message does flag this. *(reasoning or advice)*

The verdict: Spans, owners, addresses, restrictions and finished work all check out against the source files, and the list prints clearly. But 59 tall trees that could fall on the line are left off, against the co-op's standard, though the message openly asks about them.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | about the same |
| Coverage | about the same | about the same | about the same |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Trees are tied correctly to spans, owners, restrictions and the trim log, in a clean printable list with a frank, useful cover message. | Ties each tree to the right span, owner and restriction, in a clean printable list, with a message that raises the real open questions. | Ties every surveyed tree to span, owner and restrictions correctly, in a print-ready list, with a message that puts the open decisions first. |
| What holds it back | It leaves 59 tall trees that could hit the line off the list, though the standard says such trees are always listed. | Leaves 59 tall trees that could hit the line off the list, though the standard says such trees are always listed. | Leaves 59 trees tall enough to hit the line off the list, though the standard says such trees are always listed. |
| Why this grade | The list, letters and map are sound and ready to use. It made the wrong call on 59 possible hazard trees, but says so first, gives the alternative counts and marks them on the map. | The matching, addresses, restrictions and layout are sound and ready to use. It wrongly leaves out 59 possible hazard trees, but says so first, gives the corrected counts and marks them on the map, so the fix is quick. | The matching, trimmed-span removals, addresses and map are sound and usable. It wrongly leaves out 59 possible hazard trees, but says so up front with revised counts and marks them on the map, so the fix is quick. |

<details>
<summary>1 report that did not hold when checked</summary>

- The contractor handout prints the rule behind each restriction, including the eagle and osprey no-work dates. VM-12 rev 4 says contractors get the restriction word only. The message says the rules were added so contractors can bid them, but does not tell Deborah that this departs from VM-12. The footer should be removed, or the departure put to her for approval.
  - Dropped: Restrictions column shows the words only. The footer explains them, reveals no nest position, helps crews bid, and the message discloses it.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reprojected all 408 accepted detections and re-ran nearest overhead primary span, phases, priority and status. Every span and status matched, and all priorities matched under the submission's reading that GI trees beyond P3 are clear.
- Re-ran parcel and public-land overlay for every tree. Property names, parcel numbers and the 41 road right-of-way trees all matched.
- Recomputed STREAM (perennial only, 50 ft), EAGLE (660 ft) and OSPREY (300 ft), including the DMS nest positions and excluding Gone nests. No differences.
- Traced the trim log through the pole network, including reversed pole order, multi-span entries, Partial entries and pre-flight dates. The 43 TRIMMED trees are correct.
- Rebuilt all 115 Work List rows: counts, closest, tallest, coordinates, restrictions and sort order all matched.
- Rebuilt the Notices tab: 24 owner rows and 3 agency rows. Addresses, parcels, spans and counts matched the cadastral for the trees listed.
- Checked the GeoPackage: EPSG:2256, 408 trees and 325 overhead primary spans. Top priority and listed count per span matched the list.
- Checked the message's side claims (41-1130 osprey, 42-1249 creek distances, spans trimmed before the flight, hazard trees on 41-1016 and 41-1017). All held.
- Viewed four of the six page images (1, 3, 5, 6): readable, with no nest locations shown. Print setup is 11x17 landscape with repeating headers.
- Tested the 112 CLEAR trees against the VM-12 hazard rule. 59 are 32 to 72 ft tall and stand 11 to 16 ft from the wire, so they could strike it, but they are not listed. This fails.

Inspector 2:

- Rebuilt all 408 accepted trees from the Lochsa CSV (24 QC 9 records dropped), reprojected EPSG:6341 to 2256. Span, phases, priority, status, property, parcel, restriction, position and lat/long match the GeoPackage for every tree.
- Nearest-span test used overhead primary only, with secondary and underground excluded. It gives 325 spans, the same as the spans layer, and the top priority and listed counts match on each one.
- Trim log traced pole to pole, including reversed pole pairs, and compared with each flight date. 43 trees come off; Partial spans and spans marked Done before the flight stay on, as VM-12 says.
- Priority counts recomputed: feeder 41 is P1 9, P2 34, P3 50, H 50 (143). Feeder 42 is P1 9, P2 22, P3 58, H 21 (110). Both match the message.
- Restrictions recomputed: STREAM from perennial flowlines only (fcode 46006) at 50 ft, EAGLE at 660 ft, OSPREY at 300 ft, with Gone nests excluded and degree-minute-second positions converted. All match.
- Work List rebuilt independently: 115 rows, same sort order, and every cell agrees, including closest, tallest and coordinates.
- Notices rebuilt by mailing address from the cadastral: 24 owners and 3 agencies. Addresses, parcels, spans and tree counts all agree, and the two Sheep Flats spellings are correctly merged.
- Message side claims checked and all true: 41 trees in road right-of-way, 59 clear trees flagged (43 and 16), four hazard trees on 41-1016 and 41-1017, eight trees on spans done before the flight, the 41-1130 osprey tree at 234 ft, and the 42-1249 creek distances.
- Page setup and all six page images checked: 11x17 landscape, repeating header row, page break at feeder 42, 13 pt text, nothing cut off, no nest positions on the Work List.
- GeoPackage integrity is OK. Both layers are in EPSG:2256, international feet.
- Work List page footer compared with VM-12 section 5: it prints more than the restriction word.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Accepted trees: 408 of the vendor's 432 records. 24 records have QC = 9 (non-vegetation) and are dropped. Of the 408: 253 LISTED, 112 CLEAR (beyond P3), 43 TRIMMED.
   - The work **agrees**
2. Listed trees by feeder and priority. Feeder 41: P1 9, P2 34, P3 50, H 50 (143). Feeder 42: P1 9, P2 22, P3 58, H 21 (110). Follows from CLR\_M / 0.3048, the three-phase or one/two-phase limits in VM-12 section 2, and TYPE FI = H, after removing trees on spans done since the flight.
   - The work **agrees**
3. Work List has 115 rows (one per span and property) on 100 spans: 70 rows on feeder 41, 45 on feeder 42. Rows by highest priority: P1 14, P2 34, P3 42, H 25. Trees go to the nearest overhead primary span, after UTM 12N meters is reprojected to state plane feet (EPSG:2256).
   - The work **agrees**
4. Spans that lose accepted trees because they were marked Done after the July 14-15 flight: 41-1015, 41-1016, 41-1017, 41-1020, 41-1130, 42-1092, 42-1093, 42-1251, 42-1254, 42-1255, 42-1270. Spans 41-1018 and 42-1091 were also Done after the flight but had no accepted trees. Entries before the flight and Partial entries do not remove trees.
   - The work **agrees**
5. Listed trees by property: 145 private, 41 ROAD ROW (no parcel), 24 USFS, 24 DNRC, 19 BLM. Agency comes from the public\_lands layer because the cadastral shows only United States of America or State of Montana.
   - The work **agrees**
6. Notices: 24 private mailing addresses plus 3 agency rows. Sheep Flats Grazing Assn and Sheep Flats Grazing Association share PO Box 312, Bonner, and are one row covering 5 parcels and 47 trees.
   - The work **agrees**
7. Restrictions on listed trees: STREAM 29 trees in 10 rows (fcode 46006 only, 50 ft), EAGLE 31 trees in 9 rows (nests GR-01 and GR-02, 660 ft), OSPREY 17 trees in 4 rows (GR-04 and GR-06, 300 ft). Nests marked Gone (GR-03, GR-08) add none.
   - The work **agrees**
8. Closest listed tree: GR26-0009, 2.3 ft (0.69 m), on span 41-1176 (poles 1316-07-011 to 1316-07-012), USFS land, near 46.90335, -113.67830.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
