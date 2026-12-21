# Source and order existing hillside landslide data

[All jobs](../../../README.md) › [Science](../../README.md) › [Geographers](../README.md) › everyday assignment for O\*NET task 5506

> **O\*NET task:** Locate and obtain existing geographic information databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose existing datasets for a two-state landslide study from three portal catalogs, record them in a source register, and complete the Ohio bulk data order. |
|:---|:---|
| Employer (invented) | Losantiville University, Institute for Applied Geography, Cincinnati, OH |
| To hand over | Excel source register with Kentucky download list, and completed Ohio bulk order form |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Natalie Moore, Principal, Bluffline Geotechnical, Inc.  
> **To:** Gerald Zhou, Institute for Applied Geography, Losantiville University (gerald.zhou@losantiville-u.edu)  
> **Date:** Thursday, April 16, 2026  
> **Subject:** BG 26-0417, existing data for the Ohio River hillsides: need sources picked and ordered
>
> Gerald,
>
> The landslide job is funded and we start in May. I need you to find the existing data for us. No new collection and no processing.
>
> Our requirements are in data_requirements_revB.docx: ten items, three counties, and the rules for picking. Folake pulled catalog listings from the Ohio, Kentucky and federal portals on Tuesday, and they are attached with both states' tile indexes, our study area and the Ohio order form. Work from those listings. Please send back by end of day Tuesday, April 21:
>
> 1. **Source register (.xlsx).** One row per item per county. I want the source we should use and its catalog number, who holds it, data date, scale or resolution, coordinate system and vertical datum, format, how we get it, what it costs and any license terms. Say whether it meets our requirement and, if not, where it falls short. If you passed over something newer or more obvious, give me one line on why. Show the total cost.
>
>    Put the Kentucky download list on its own sheet in the same workbook: every lidar and imagery file we need, by file name, with sizes. Our IT will run it straight from that.
>
> 2. **Ohio bulk order (OGX-12, .xlsx).** Filled in on their form, tile list included, ready for me to sign. Leave the signature and date blank. Everything we need from Ohio by tile goes on the one order.
>
> If I have to sign or send anything else to get a dataset, make that plain in the register.
>
> Natalie Moore  
> Bluffline Geotechnical, Inc.  
> (859) 555-0142

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CMDL\_catalog\_2026-04-14.xlsx](inputs/CMDL_catalog_2026-04-14.xlsx) · Excel workbook, 11 KB
- [CMDL\_tile\_index.geojson](inputs/CMDL_tile_index.geojson) · map data, 47 KB
- [OGX-12\_bulk\_order\_form.xlsx](inputs/OGX-12_bulk_order_form.xlsx) · Excel workbook, 10 KB
- [OGX\_catalog\_2026-04-14.csv](inputs/OGX_catalog_2026-04-14.csv) · CSV table, 14 KB
- [OGX\_tile\_index.geojson](inputs/OGX_tile_index.geojson) · map data, 44 KB
- [data\_requirements\_revB.docx](inputs/data_requirements_revB.docx) · Word document, 38 KB
- [federal\_catalog\_2026-04-14.json](inputs/federal_catalog_2026-04-14.json) · JSON data, 13 KB
- [study\_area.geojson](inputs/study_area.geojson) · map data, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BG26-0417\_source\_register.xlsx](output/BG26-0417_source_register.xlsx) · Excel workbook, 22 KB
- [kenton\_boundary.geojson](output/kenton_boundary.geojson) · map data, 1 KB
- [OGX-12\_order\_BG26-0417.xlsx](output/OGX-12_order_BG26-0417.xlsx) · Excel workbook, 11 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Natalie,
>
> The source register and the Ohio order are ready. 28 of the 30 item-and-county rows meet Rev B. The total cost is **\$483.75**, and each source is under your \$400 limit.
>
> **Two rows fall short**
> - **Campbell landslide inventory:** only points are available, with no slide outlines, and some may be up to 500 ft off. This weakens your model training data there. The polygon version isn't due until 2027.
> - **Kenton building footprints:** captured in March 2018, before your 2020 cutoff. The federal layer was posted later, but its images are older and it leaves out small buildings.
>
> **Three things need your action**
>
> | What | What you do | Cost |
> |---|---|---|
> | Ohio order OGX-12 | Sign and date it. Ohio should have it by Friday, April 24. | \$158.75 |
> | Kenton parcels | Ask for license NKMP-4, sign it as an officer of the firm, and attach `kenton_boundary.geojson`. | \$250.00 |
> | Campbell parcels | Send a written request. | \$75.00 |
>
> - **Ohio timing:** Ohio ships within 15 business days of getting the signed form. April 24 means it ships by May 15, a week before your May 22 date.
> - **Ohio order contents:** 33 tiles for each of three products, 15.42 GB in all, on one 32 GB drive. I'm named on the form as preparer.
> - **Kenton license:** the blank license wasn't in the files. I assumed a Principal counts as an officer, so please check. Send only the Kenton boundary, because the full study area is too big for the clip prices. The license requires deleting the file after 24 months or renewing.
> - **Where to send and how to pay:** the listings give no address for any of the three, and no payment method for the two Kentucky offices. Wording for both Kentucky requests is on the "Sign and send" sheet.
>
> **For your technical team**
> - **Kentucky downloads:** 96 files, 23.38 GB, each listed once.
> - **Kenton's east edge:** two tiles there exist only in the Campbell collections. About 81 acres of Kenton therefore get 2019 lidar and 2022 imagery instead of 2023 and 2024.
> - **Lining up the flights:** the geoid changes between the earlier and current lidar in all three counties. The pairs are on the "Notes" sheet.
> - **Gaps at the state line:** about 3 acres have no tile in their own state's index. They fall inside tiles you're already getting from the other state. Ohio doesn't say whether its tiles are filled past the line, which affects about 1 acre in Campbell.
>
> Everything here comes from the April 14 listings. I have not opened or downloaded any of the datasets.
>
> Gerald
>
> Files are in output/:
> - BG26-0417_source_register.xlsx
> - OGX-12_order_BG26-0417.xlsx
> - kenton_boundary.geojson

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

- **Nothing**. The source choices follow the client's rules. Tile lists, file names, sizes and costs match the supplied indexes and catalogs. The Ohio form is ready to sign, and shortfalls and required signatures are clearly flagged.
- **Nothing** (counts). The sources follow the client's picking rules, and the map tiles, file names and costs I checked match the supplied listings. The order form is ready to sign, and the two shortfalls and three sign-or-send steps are clearly flagged.
- **Nothing**. The source choices follow the client's rules, and the map tile lists, file sizes and costs match the supplied catalogs. The Ohio order is ready to sign, and both shortfalls and every signature needed are clearly flagged.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The register picks the right source for all 30 entries and openly flags the two that fall short. The map tiles, file names, sizes and \$483.75 total check out, and the Ohio order is ready to sign. No real mistakes were found.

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
| What it does best | Every source pick, tile count, file size and cost checks out, including two Kenton edge tiles filed under the neighbouring county's lidar and imagery. | Source choices, tile lists, file sizes and costs all check out, and the items needing signature come with deadlines and ready-to-send wording. | Every source pick, tile list, file size and fee checks out against the catalogs, including the two Kenton boundary tiles filed under Campbell. |
| What holds it back | The register is 18 dense columns in small type, so it is hard to read when printed. | The register is very wide with dense small text, so the main table is hard to read when printed. | The 18-column register is dense and prints very small, and some notes on slivers and tiles are terse for a busy principal. |
| Why this grade | The Ohio order can be signed as it stands and the download list run as it stands. It avoids the catalog traps, admits the two shortfalls, and adds a boundary file and request wording most professionals would omit. | I rechecked all 33 Ohio tiles and 96 Kentucky files against the maps, and they match exactly. It avoids the tempting wrong sources, admits two shortfalls, and adds a boundary file that secures the cheaper parcel price. | The order can be signed and the download list run as they stand. It avoids the catalog traps, admits the two shortfalls, cuts the Kenton parcel cost with a supplied boundary, and drafts the request letters. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Source choices, costs, the Ohio order and all 96 Kentucky files match the listings and map indexes. The one overstated note concerns about 2 of 17,101 acres and changes nothing that gets ordered or downloaded.
- **Nothing** (counts). The source choices, costs, Ohio tile order and Kentucky file list all match the listings supplied. The one confirmed slip, a note on about 2 acres of 17,101, changes nothing ordered, downloaded or signed.
- **Nothing**. The source choices, map tiles, file names, sizes and costs match the supplied listings, and the order is ready to sign. The one wrong note affects about 2 of 17,101 acres and changes nothing ordered or downloaded.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The notes say Kentucky fills its boundary tiles to the edge, so two Ohio slivers look covered. The listings say this for the newer lidar and imagery, not the 2012 lidar, which should be marked unknown. About 2 acres are affected. *(fact or figure)*

The verdict: The register, Kentucky download list and Ohio order are accurate and ready to use: sources, tiles, file sizes and the \$483.75 total all check out. The only slip is an overstated note about 2012 lidar coverage on about 2 acres.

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
| What it does best | It picks the right source in every row, with exact tile lists and costs, and an Ohio order ready to sign. | Every source pick, tile and cost checked holds up, including the two boundary tiles that exist only in the neighbouring county's older collection. | Every source, tile count, file list and cost is right, and the Ohio form is ready to sign with the timing worked out. |
| What holds it back | The 18-column register is dense with small print, and one note overstates how Kentucky's 2012 lidar covers two tiny boundary slivers. | The 18-column register prints very small, and one note overstates lidar coverage for about two acres along the state line. | One note overstates how fully Kentucky's 2012 lidar covers about two acres of Ohio slivers, and the register is wide and dense. |
| Why this grade | Tile counts matched my own check against the maps. It avoids the tempting wrong sources, admits the two shortfalls, and adds the Kenton boundary file and request wording. The only slip affects about two acres. | The order can be signed as it stands and IT can run the download list. It avoids the misleading newer listings, admits both shortfalls, and supplies the boundary file and request wording. Most professionals would miss something here. | It avoids the traps in the listings, orders exactly the right tiles, admits the two shortfalls, and supplies the cheaper parcel boundary and request wording. Most professionals would miss at least one of these. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Source choice: worked through all 30 item-and-county rows against Rev B and the three catalogs. Every pick matches mine. 28 meet the requirement; Campbell landslides and Kenton footprints do not.
- Register fields: compared catalog numbers, holders, dates, resolution, EPSG codes, vertical datum and geoid, format, access, fees and license terms with the listings. No errors found.
- Ohio tiles: intersected the study area with the OGX index. 33 tiles touch Hamilton, the order lists exactly those 33 in ID order, and all are marked A, B and C.
- Ohio volume: 3,865.8 + 914.1 + 10,642.7 MB = 15.42 GB, which fits the 32 GB drive (28 GB usable). Correct.
- Ohio fee: 99 x \$1.25 + \$16 + \$19 = \$158.75. Correct.
- Kentucky download list: 32 tiles x 3 = 96 files and 23.38 GB. File names, sizes, catalog numbers and county tags all match the index, with no duplicates, omissions or extras.
- Total cost: \$158.75 + \$75 + \$250 = \$483.75. The formulas sum correctly.
- Kenton clip: 4.64 sq mi, so the \$250 tier is right. The supplied boundary file is identical to the Kenton part of the study area.
- Kenton east edge: two tiles are filed only under the Campbell collections, covering about 81 acres. Confirmed.
- State-line slivers: 1.6, 0.5 and 1.0 acres, and the named covering tiles are right. The nearest excluded Ohio tile is about 29 ft away. Confirmed.
- Passed-over counts: OGX-EL-0027 is partly filled in 20 tiles and empty in 13; OGX-IM-0058 reaches 15 of 33. Confirmed.
- Shipping dates: 15 business days from 24 April is 15 May, and from 1 May is 22 May. Correct.
- Order form: printed text is unchanged from the blank, requester details and PO match Rev B, and signature and date are blank.
- Page images viewed (register pages 1, 2, 3 and 6; order form pages 1 and 2): readable, with no missing content.

Inspector 2:

- Read all 47 state and 18 federal listings and picked a source for each of the 30 item-and-county rows against Rev B: same picks as the register. 28 meet, and the two shortfalls (Campbell landslides, Kenton footprints) are right.
- Checked register dates, scales, EPSG codes, geoids, formats, access, costs and license terms against the catalogs: they match.
- Intersected the Ohio tile index with the Hamilton part: 33 tiles, identical to the order's tile list and in ID order. Nearest tile left out is S1420415, 28.9 ft outside, as stated.
- Recalculated Ohio volumes: 3.87 + 0.91 + 10.64 = 15.42 GB, which fits the 32 GB drive (28 GB usable).
- Recalculated the Ohio fee: 99 x \$1.25 + \$16 + \$19 = \$158.75, correct.
- Compared OGX-12 with the blank form: no printed text changed, signature and date left blank, and contact, PO and address correct.
- Intersected the Kentucky tile index with Campbell and Kenton: 32 tiles, 96 files, 23.38 GB. Every file name, size, catalog number, year and county tag matches the index, with no duplicates.
- Kenton east-edge tiles N4280E5275 and N4285E5275 exist only in the 2019 and 2022 collections and cover 80.7 acres: correct.
- State-line gaps: 2.1 acres in Hamilton and 0.96 acre in Campbell, all inside tiles already being obtained from the other state: correct.
- OGX-EL-0027 is partly filled in 20 and empty in 13 of the 33 tiles, and OGX-IM-0058 reaches 15: correct.
- Total cost \$483.75 and the supplier subtotals trace and add up.
- 15 business days from 24 April 2026 is 15 May, and from 1 May is 22 May: correct.
- kenton\_boundary.geojson is identical to the Kenton part of the study area. 2,967.5 acres is 4.64 sq mi, so the \$250 clip price applies.
- Viewed page images of the register, Sign and send, Notes and order sheets: readable, nothing cut off that hides content.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Hamilton County, items 1-10 in order: OGX-EL-0031 (2020 QL2), OGX-EL-0007 (2007), OGX-IM-0052 (2023, 6 in), OGX-GE-0011, OGX-GE-0033, FED-0102, OGX-HY-0018, OGX-ST-0009, OGX-TR-0002, OGX-CA-0061. All meet the requirement. Newer items passed over: 2012 river-bank lidar OGX-EL-0027 (covers only a strip), 2025 ortho OGX-IM-0058 (3-band, partial coverage), street centerlines OGX-TR-0011 (no maintaining agency).
   - The work **agrees**
2. Campbell County, items 1-10 in order: CMDL-1019 (2019), CMDL-1012 (2012), CMDL-1122 (2022, 6 in), CMDL-2004, CMDL-2016, FED-0103, CMDL-2108, CMDL-2203, CMDL-2301, CMDL-2404. All meet the requirement except item 5: CMDL-2016 is points with +/-50 to 500 ft location and no slide outlines; the polygon inventory CMDL-2022 is not released until 2027.
   - The work **agrees**
3. Kenton County, items 1-10 in order: CMDL-1023 (2023), CMDL-1012 (2012), CMDL-1124 (2024, 3 in), CMDL-2004, CMDL-2021, FED-0103, CMDL-2108, CMDL-2206, CMDL-2301, CMDL-2411. All meet the requirement except item 8: CMDL-2206 was captured March 2018, before the 2020 limit; FED-0601 is older (2012-2017) and omits small buildings. The 2025 ortho CMDL-1127 is newer but partner-only with no commercial use. The Phase 3 lidar CMDL-1031 (2026) is unreleased.
   - The work **agrees**
4. Ohio order: 33 tiles touch the study area, each for three products (OGX-EL-0007 0.91 GB, OGX-EL-0031 3.87 GB, OGX-IM-0052 10.64 GB; about 15.42 GB in all), from intersecting the tile index with the study area.
   - The work **agrees**
5. Ohio order charge: 99 tile-products x \$1.25 = \$123.75, plus the 32 GB USB drive at \$16.00 (28 GB usable), plus out-of-state shipping to Covington, KY at \$19.00 = \$158.75.
   - The work **agrees**
6. Kentucky download list: 32 tiles x 3 files (2012 lidar, Phase 2 lidar, ortho) = 96 files, about 23.4 GB. By the index, 23 tiles are filed under the Campbell collections (2019 lidar, 2022 ortho) and 9 under the Kenton collections (2023 lidar, 2024 ortho). Two of the 23 Campbell-filed tiles also touch Kenton's part.
   - The work **agrees**
7. Total data cost \$483.75: Ohio order \$158.75, Campbell parcels \$75, Kenton parcels \$250 (clip tier up to 10 sq mi, since the Kenton part is 2,967 acres or 4.6 sq mi). Everything else is free. No single source exceeds the \$400 approval limit.
   - The work **agrees**
8. Client actions beyond signing OGX-12: an officer of the firm signs license NKMP-4 for the Kenton parcels (about 10 business days), and a written request naming project and use goes to the Campbell valuation office (about 5 business days). Geoids differ between flights: Ohio GEOID03 (2007) and GEOID18 (2020); Kentucky GEOID09 (2012), GEOID12B (2019) and GEOID18 (2023).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
