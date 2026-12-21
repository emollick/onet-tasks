# Update the curb inventory and map

[All jobs](../../../README.md) › [Science](../../README.md) › [Urban and Regional Planners](../README.md) › everyday assignment for O\*NET task 22227

> **O\*NET task:** Prepare, develop and maintain maps and databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a business district's curb-regulation database from a field walk and City work orders, then produce the matching GIS layer and a printable map. |
|:---|:---|
| Employer (invented) | Blenheim Avenue Association (property-based business improvement district), San Jose, CA |
| To hand over | Excel database, GeoJSON layer and 11x17 PDF map |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Blenheim Avenue Association | Work Order BAA-26-0417**
>
> **Submitted:** Thu, Nov 12, 2026, 11:52 AM  
> **By:** Regina Ryan, Executive Director (rryan@blenheimavenuesj.org)  
> **Assigned to:** Planning  
> **Due:** Tue, Nov 17, noon  
> **Subject:** Curb inventory, 2026 update and map
>
> Between meetings so this is quick. Miguel and Olga finished the annual curb walk last week and I have the City's list of curb work orders for the year. Please bring the inventory up to date and make the map.
>
> I'm meeting Kenneth Mitchell at City DOT on Wed the 18th. He wants our layer to load into theirs, and I'll have the map on the table, printed 11x17. Julia Bradley is coming for the board and she'll be reading it across a table, so it can't look like last year's, which was a screenshot.
>
> What I need back:
>
> 1. `curb_inventory_2026.xlsx`: same workbook, all sheets brought up to the November 2026 walk. On Summary, keep the 2025 totals next to the 2026 ones. People always ask how many meters we lost.
> 2. `curb_segments_2026.geojson`: the layer, matching the workbook.
> 3. `curb_map_2026.pdf`: one 11x17 page.
>
> Our data standard (Rev. 4) covers codes, IDs and what goes on the map. The walk log only has what changed plus a few spot checks. If it isn't in the log, they looked and it's the same as last year.
>
> Attached:
> - curb_inventory_2025.xlsx
> - curb_segments_2025.geojson
> - curb_walk_log_2026-11.csv
> - city_curb_work_orders_2026-10-30.pdf
> - curb_data_standard_rev4.docx
> - blockfaces.geojson, street_base.geojson, parcels.geojson (base layers, current)
>
> Thanks. Back to back until 5.
>
> Regina

Files that came with it ([all of them as text](inputs-as-text.md)):

- [blockfaces.geojson](inputs/blockfaces.geojson) · map data, 5 KB
- [city\_curb\_work\_orders\_2026-10-30.pdf](inputs/city_curb_work_orders_2026-10-30.pdf) · PDF, 4 KB
- [curb\_data\_standard\_rev4.docx](inputs/curb_data_standard_rev4.docx) · Word document, 38 KB
- [curb\_inventory\_2025.xlsx](inputs/curb_inventory_2025.xlsx) · Excel workbook, 21 KB
- [curb\_segments\_2025.geojson](inputs/curb_segments_2025.geojson) · map data, 38 KB
- [curb\_walk\_log\_2026-11.csv](inputs/curb_walk_log_2026-11.csv) · CSV table, 4 KB
- [parcels.geojson](inputs/parcels.geojson) · map data, 18 KB
- [street\_base.geojson](inputs/street_base.geojson) · map data, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [curb\_inventory\_2026.xlsx](output/curb_inventory_2026.xlsx) · Excel workbook, 24 KB
- [curb\_map\_2026.pdf](output/curb_map_2026.pdf) · PDF, 59 KB
- [curb\_segments\_2026.geojson](output/curb_segments_2026.geojson) · map data, 39 KB

curb\_map\_2026.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="curb_map_2026.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Regina,
>
> The inventory, the layer and the map are done, all from the November 4–5 walk and matching each other. The layer opened cleanly in standard GIS software, in the State Plane coordinates our standard calls for. I could not test it against Kenneth's system.
>
> **Meters: 98 last year, 96 now.** Five came out and three went in. The breakdown is also on the Summary sheet.
>
> | Change | Meters | Why |
> |---|---|---|
> | Removed | B107 | Loading zone lengthened |
> | Removed | B215, B218, B220 | Midblock crosswalk |
> | Removed | B402 | Bus stop lengthened |
> | Added | B309, B311 | Parklet removed |
> | Added | B316A | Driveway closed |
>
> All parking spaces, metered or not, went from 151 to 147.
>
> **To raise with Kenneth**
> - **Unexplained red paint:** there is about 10 ft of brushed-on red by the driveway on the north side of the 400 block, at meter B409. It has no stencil and no work order, and the meter still works. Under our standard it stays metered, with a note.
> - **Daylighting still to be painted:** the Santa Rosa corners and the 200 block crosswalk are scheduled for January 2027. The map shows them as unpainted no-parking.
> - **Bagged meters:** B110 and B112 are bagged for a scaffold through December 18. The City's list doesn't mention it. I counted them as in service, assuming the closure runs under six months; the log gives no start date.
>
> **Judgment calls**
> - **Damson driveway:** Olga measured the one south of Blenheim from the Blenheim corner. I converted it to our stationing, so it runs from 89 to 119 ft.
> - **Midblock crosswalk:** our standard doesn't say what days and hours to enter for a crosswalk, so I left them blank, as we do for driveways.
> - **Bus stops:** they are purple on the map so they don't read as ordinary red curb. The 400 block south stop is actually painted red.
>
> **The map:** Blenheim is split into two strips at Mirabelle so it reads across a table. Each strip is turned to fit the page and has its own north arrow. Print at 100%, not "fit to page," or the 1 inch = 80 ft scale will be off.
>
> Files are in output/:
> - curb_inventory_2026.xlsx
> - curb_segments_2026.geojson
> - curb_map_2026.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All three files agree with each other, the walk log and the City's work orders. The meter loss is explained line by line, and the printed map is clear, to scale and ready for the table.
- **Nothing** (counts). Every change from the walk and the City's list is entered correctly, the map layer matches the workbook, totals add up, the meter loss is explained, and the printed map is clear and complete.
- **Nothing**. Every curb change I checked against the walk log and City orders is entered correctly. The workbook and map layer match line for line, the meter count reconciles from 98 to 96, and the map is clear and print-ready.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook, map layer and printed map agree with each other and correctly reflect the walk and the City's completed work, including the meter count falling from 98 to 96. The map is clear and to scale. No mistakes were found.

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
| What it does best | It turns the messy walk log and City work orders into a correct inventory, with layer, workbook and map all agreeing on every segment. | Every tricky field note is resolved correctly, and the workbook, map layer and printed map all agree to the foot. | It applies every field change and code rule correctly, so the workbook, the layer and a clean, readable printed map all agree. |
| What holds it back | Small items such as the unauthorized red paint sit only in the notes column, with nothing pointing Regina to them before her City meeting. | Judgment calls, such as the driveway measured from the opposite end, are not flagged for Regina before her City meeting. | The unapproved red paint by meter B409 and the January work still to come sit in notes or go unmentioned before the City meeting. |
| Why this grade | Every tricky case was handled correctly, including a distance measured from the wrong end and unofficial red paint. The meter losses are explained line by line, and the printed map is clear enough to read across a table. | All three files are ready to use. The count avoids the traps in the field notes, the meter change is explained one by one, and the map is clean enough to read across a table. | The tricky items, such as a driveway measured from the wrong end and unofficial red paint, are handled correctly. The meter losses are explained one by one, and the map reads easily across a table. Most professionals would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The inventory, map layer and totals agree with each other and with the walk log and City work orders. One bus stop is purple rather than red, but it is clearly labeled, explained, and misleads nobody.
- **Nothing** (counts). Every curb change matches the walk log and City list, and the workbook, layer and map agree. The purple bus stop is clearly labeled, explained in the message, and misleads nobody about where parking is allowed.
- **Nothing**. Workbook, layer and map agree with each other, the walk log and the City's list. The one purple bus stop that should be red is clearly labeled, explained in the message, and changes no count or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The map draws the red-painted bus stop on the south side of the 400 block in purple. The association's standard says painted curb is drawn in its paint color, so it should be red with the bus stop label. Only the message mentions the red. *(layout or craft)*

The verdict: The workbook, map layer and map agree with each other and correctly reflect the 2026 curb walk, including the drop from 98 to 96 meters. The one slip is a red-painted bus stop drawn in purple, against the association's own map rule.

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
| What it does best | Workbook, layer and map agree with each other and correctly handle the tricky walk-log entries, including the driveway measured from the wrong end. | Every curb change is correctly reconciled from walk log, work orders and standard, and the workbook, layer and map agree exactly. | It reconciles the walk log, City work orders and data standard correctly, so workbook, layer and map agree and the meter loss is explained. |
| What holds it back | The red-painted bus stop on the 400 block is drawn purple, against the association's own rule that painted curb shows its paint color. | The map draws the red-painted 400 block bus stop in purple, against the association's own standard, and only the message says so. | The red-painted bus stop on the 400 block is drawn purple, against the association's own rule, and only the message says so. |
| Why this grade | All three files are ready for the City meeting. The meter count is right and explained meter by meter, the map reads across a table, and open issues are flagged. The one color slip is disclosed in the message. | The records are right, including traps such as a driveway measured from the wrong end and unauthorized red paint. The map reads across a table, and meter losses are explained. Only one colour choice departs from the standard. | Every tricky curb change was handled correctly, the meter count is explained line by line, and the map reads easily across a table. The one color slip is harmless and disclosed. Most professionals would miss something more important. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 20 faces from the 2025 inventory, walk log, City work orders and Rev. 4: codes, stations, hours, limits, meters, IDs and sources in the 2026 Segments sheet all match.
- Continuity: no gaps or overlaps, every face adds up to its Blockfaces length, 4,744 ft in total, and no neighboring segments left unmerged.
- Space counts: GRN, TLP and UNR equal length/20 rounded down, and MTR equals the number of meters listed. No errors.
- Summary: 2025 totals recomputed from the old workbook (98 meters, 151 spaces) and 2026 totals (96 meters, 147 spaces) are right, as is the meter reconciliation (5 out, 3 in).
- Damson driveway: the reversed wheel reading converts correctly to 89-119 ft (141-52 and 141-22).
- Midblock daylighting: it sits on the approach side for each travel direction (N side WB 232-252, S side EB 200-220). Correct.
- Retired sheet: 16 new retirements, with last-standing extents, City completion dates and successor IDs all correct.
- GeoJSON: 100 features in EPSG:2227, every attribute equals the workbook, and every line falls on its blockface at the right stations (within 0.1 ft).
- Map: 17x11 in page, fonts embedded, scale bar measures 1 in = 80 ft, both north arrows fit the strip rotations, and legend feet and spaces match the Summary.
- Map content: segments, space labels, Mirabelle one-way arrows, district line, walk date and sources are present and legible. Bus stop color departs from Rev. 4.
- Message: meter table, work order facts and judgment calls checked against the inputs. They agree.

Inspector 2:

- Rebuilt the expected 2026 segments from the walk log, work orders and Rev. 4 standard, then compared all 100 rows on stations, codes, hours, limits, spaces, meters and sources: no errors found.
- Checked that segments meet end to end and fill each of the 20 faces, with no identical neighbours left unmerged: all pass, and the total is 4,744 ft.
- Recounted meters and recalculated length/20 spaces: 98 to 96 meters and 151 to 147 spaces are both correct. The 2025 Summary values match the 2025 workbook.
- Checked the Damson driveway, which was measured from the Blenheim corner: 141-52=89 and 141-22=119, so 89 to 119 ft is correct.
- Checked new and retired IDs for next unused number, no reuse, west piece keeping its ID, retirement dates, reasons and replacement IDs: all 16 new retirements are correct.
- Checked daylighting by approach side, painted at Damson and Mirabelle and unpainted at Santa Rosa, Quince, Tilton and the midblock crosswalk: correct.
- Compared the GeoJSON with the workbook field by field: 100 features, no differences, and EPSG:2227 is declared.
- Compared GeoJSON lines with the blockface stationing: all within 0.02 ft, and the bend in the 300 block is kept.
- Checked the map PDF: one 17x11 in page with fonts embedded. Measured upper-strip curb bars and the scale bar agree with 1 in = 80 ft.
- Read the map at high resolution: segment order, colours, space counts, legend totals, Mirabelle one-way arrows, north arrows, district line, names and addresses match the data, and nothing is unreadable.
- Checked the message against the files: the meter table, unexplained red paint, bagged meters and scheduled daylighting statements are supported. The purple bus stops are disclosed as a judgment call. The claim that the layer opened in GIS software was not tested.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 2026 feet by code: RED 347, NSD 160, XWK 24, BUS 182, YEL 317, WHT 106, GRN 44, ADA 66, MTR 2,112, TLP 596, UNR 440, PKL 0, DWY 350. Total 4,744 ft, equal to the sum of the 20 blockface lengths and unchanged from 2025; every face tiles with no gap or overlap.
   - The work **agrees**
2. Meters go from 98 to 96: five removed (B107, B215, B218, B220, B402) and three added (B309, B311, B316A). Other 2026 spaces: GRN 2, ADA 3, TLP 27, UNR 19; all spaces 147 against 151 in 2025.
   - The work **agrees**
3. There are 100 live segments (99 in 2025). 16 IDs are retired this year and 17 new ones issued; the Retired sheet grows from 4 rows to 20. The order of new numbers within one face may vary.
   - The work **agrees**
4. New midblock crosswalk is XWK at 220-232 on both 200-block faces. Bare curb on the approach side is NSD: 232-252 on BL-200-N (westbound) and 200-220 on BL-200-S (eastbound), because the City's red paint there is only scheduled.
   - The work **agrees**
5. Damson and Mirabelle approach legs (8) become RED; on BL-100-S the new red merges with the old to make 343-374, and on DA-S-E red is 118-141 with yellow cut to 83-118. Santa Rosa, Quince and Tilton corners stay NSD (6 corner segments).
   - The work **agrees**
6. Matching neighbors merge: BL-300-N meters 20-218 (9 meters, keeps BL-300-N-01) and BL-300-S meters 136-314 (8 meters, keeps BL-300-S-04). BL-200-N meters split into 176-220 (keeps BL-200-N-03) and 252-296 (new ID).
   - The work **agrees**
7. DA-S-W was wheeled from the Blenheim end, so the 22-52 driveway converts to 89-119: TLP 0-89 (4 spaces), DWY 89-119, RED 119-141.
   - The work **agrees**
8. All Blenheim meters change to Mon-Sat 9A-8P, limits unchanged (60 min on the 200 block, 120 elsewhere); Mirabelle meters stay 9A-6P. The scaffold closure (BL-100-S 127-171, to 12/18/26) and the unstenciled red paint (BL-400-N 212-222) go in NOTES only, with both segments still MTR and all meters counted.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
