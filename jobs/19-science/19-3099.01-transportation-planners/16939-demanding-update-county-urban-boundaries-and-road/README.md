# Update county urban boundaries and road classes

[All jobs](../../../README.md) › [Science](../../README.md) › [Transportation Planners](../README.md) › demanding assignment for O\*NET task 16939

> **O\*NET task:** Define or update information such as urban boundaries or classification of roadways.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Redraw a Florida county's urban boundaries from the 2020 Census, reclassify every inventoried road, and answer twenty local agency requests. |
|:---|:---|
| Employer (invented) | Tidewell Merritt Associates, Inc., Tampa, FL |
| To hand over | Excel workbook, GeoJSON boundary file, one 11 x 17 PDF map and a two-page Word memo |
| Time a person needs from scratch | **60 hours** (three estimates: 50, 60, 64) |
| Left for a person after the AI | **2 hours 7 minutes**, so 96.5% of a person's time is saved (three judges: 1 hour 55 minutes, 2 hours 7 minutes, 2 hours 25 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Judith Flores <jflores@tidewellmerritt.com>  
> **Date:** Monday, May 4, 2026, 8:12 AM  
> **Subject:** Hatcher County urban boundary and functional class package
>
> Good morning,
>
> I hope you had a restful weekend. I have a good one for you, and I'm so glad it is landing on your desk.
>
> As you know, we are the on-call planner for the Hatcher County TPO. The county was held out of the statewide 2020 Census round after the hurricane, so it is still working from the 2014 urban boundaries and road classes. Helen Berry at the TPO has now asked us to put together the full update, and it goes to Kenneth Fox at the District once her board has acted on it.
>
> Please prepare the package from start to finish. That means new adjusted urban boundaries, a proposed functional class for every segment in the county inventory, and an answer to each request the local agencies sent in. Where the agencies want something you don't agree with, make the call and give the reason. I will back you.
>
> What I need from you:
>
> - the workbook (.xlsx)
> - the boundary file (.geojson)
> - the map, one 11 x 17 sheet (.pdf)
> - the cover memo to Kenneth and Helen, two pages at most (.docx)
>
> Kenneth's procedures, in the folder, set out the sheets and fields he expects in each. Please follow his layout so it doesn't bounce on a formality.
>
> The folder also has the roadway inventory and its line work, the TPO's trip data, the 2020 census blocks and urban area list, the current boundaries, a land use layer, the agency letters, a note from Marlow County about the roads we share, the current TIP, and Natalie Sanders' memo on Veterans Parkway.
>
> The memo goes to Helen's technical committee on May 20. Her members are city and town staff, and most of them will want to know what this means for their own roads and their own projects, so please write it with them in mind.
>
> Could I have everything by end of day Thursday, May 14? That leaves me time to read it properly before it goes out.
>
> Thank you so much for taking this on. I know it's a lot of pieces, and I really appreciate the care you put into this kind of work.
>
> Warmly,  
> Judith
>
> Judith Flores, AICP  
> Planning Group Manager  
> Tidewell Merritt Associates, Inc., Tampa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [census\_urban\_areas\_2020.csv](inputs/census_urban_areas_2020.csv) · CSV table, 1 KB
- [current\_urban\_boundaries.geojson](inputs/current_urban_boundaries.geojson) · map data, 3 KB
- [district\_uab\_fc\_procedures\_rev6.pdf](inputs/district_uab_fc_procedures_rev6.pdf) · PDF, 8 KB
- [hatcher\_blocks\_2020.geojson](inputs/hatcher_blocks_2020.geojson) · map data, 484 KB
- [hatcher\_roads.geojson](inputs/hatcher_roads.geojson) · map data, 63 KB
- [hatcher\_roadway\_inventory.xlsx](inputs/hatcher_roadway_inventory.xlsx) · Excel workbook, 33 KB
- [land\_use\_features\_2026.geojson](inputs/land_use_features_2026.geojson) · map data, 9 KB
- [local\_agency\_request\_letters.pdf](inputs/local_agency_request_letters.pdf) · PDF, 8 KB
- [marlow\_county\_line\_email.eml](inputs/marlow_county_line_email.eml) · email, 2 KB
- [tip\_fy2026\_2030\_extract.xlsx](inputs/tip_fy2026_2030_extract.xlsx) · Excel workbook, 6 KB
- [trip\_characteristics\_2025.csv](inputs/trip_characteristics_2025.csv) · CSV table, 16 KB
- [veterans\_parkway\_after\_opening\_memo.docx](inputs/veterans_parkway_after_opening_memo.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [hatcher\_uab\_fc\_cover\_memo.docx](output/hatcher_uab_fc_cover_memo.docx) · Word document, 41 KB
- [hatcher\_uab\_fc\_workbook.xlsx](output/hatcher_uab_fc_workbook.xlsx) · Excel workbook, 62 KB
- [hatcher\_urban\_boundaries\_2020.geojson](output/hatcher_urban_boundaries_2020.geojson) · map data, 6 KB
- [hatcher\_urban\_boundary\_fc\_map\_11x17.pdf](output/hatcher_urban_boundary_fc_map_11x17.pdf) · PDF, 677 KB

hatcher\_urban\_boundary\_fc\_map\_11x17.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="hatcher_urban_boundary_fc_map_11x17.pdf, page 1" width="420"></a>

hatcher\_uab\_fc\_cover\_memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="hatcher_uab_fc_cover_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Judith,
>
> The Hatcher County package is ready for your read: the workbook, the boundary file, the 11 x 17 map and the two-page cover memo. The boundary file agrees with every segment's urban code, and all mileposts add back to the original inventory.
>
> **What the committee will notice first**
> - **Lake Minette becomes rural.** It had 4,312 people at the census, and federal law requires 5,000 for an urban area.
> - **Arden Springs becomes urban** for the first time, with 6,483.
> - **Veterans Parkway becomes Other Principal Arterial.** Fort Hatcher asked for expressway, but the parkway has 12 at-grade junctions and no interchanges.
> - **Hatcher Avenue becomes Minor Arterial.** Fort Hatcher asked to keep its present class.
> - **None of Fort Hatcher's six requests is met as asked.** Helen may want to call Andrew Ramirez before May 20.
>
> **Call before the meeting**
> - **Shoreline Drive:** the Town's \$1.18 million federal resurfacing project (2026/27) loses eligibility once the package is approved. The Town and TPO need to ask the District now whether the funds can be authorized first.
> - **Spring Street:** the last 0.54 mile of the project, up to Ridge Road, falls outside the new Arden Springs boundary and won't be eligible.
>
> **Judgment calls to check**
> - I raised Dairy Road and Lemon Street to Minor Arterial and swapped the classes of the new and old Ridge Road. No agency asked for these changes.
> - I added the airport as a traffic generator. It is half a mile from the urban edge and needed three pasture blocks to connect it. This makes Airfield Road eligible without raising its class.
> - Harmony Lakes stays a separate piece of the Fort Hatcher area, because the land between is protected swamp.
> - Where a road forms the boundary, it is coded urban and the line is drawn 50 feet outside it.
> - Rural Minor Arterial is 6.1% of rural miles against the District's 6% limit. The memo explains why.
> - I changed the owner of Hatcher Avenue to the City, as the County noted.
>
> **Before it goes out**
> - I worked without internet access, so the federal law points are from memory. Please have someone check 23 U.S.C. 101(a), and 133(g) on rural minor collector funding.
> - The memo is from the firm, with no individual named. It leaves the TPO Board date open because I did not have one.
>
> Files are in output/:
> - hatcher_uab_fc_workbook.xlsx
> - hatcher_urban_boundaries_2020.geojson
> - hatcher_urban_boundary_fc_map_11x17.pdf
> - hatcher_uab_fc_cover_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 55 minutes**. The road classes, answers to agencies and funding warnings are sound and clearly explained. But the Fort Hatcher boundary is in two pieces where federal guidance wants one, so the District could send the package back.
  - Join Harmony Lakes to the rest of Fort Hatcher with a strip along SR 646, then update the boundary file, road segments, block notes, mileage totals, map and memo to match. (1 hour 30 minutes)
  - Correct the memo and workbook explanation for exceeding the rural Minor Arterial limit, naming the Dairy Road upgrade as a cause, and recheck the percentage after the boundary changes. (15 minutes)
  - On the county map, move the Ridge Road Realignment label beside its road or add a pointer, so nobody mistakes the Fairgrounds Road stub for it. (10 minutes)
- **2 hours 7 minutes** (counts). The road decisions, replies to agencies and funding warnings are sound and usable. But the main city's boundary is in two pieces, which federal guidance does not allow, so the District would probably send the package back.
  - Join Harmony Lakes to the rest of Fort Hatcher with a strip along SR 646, then update the boundary file, road codes, block list, mileage, map and memo. (1 hour 40 minutes)
  - Correct the explanation, in memo and workbook, of why rural Minor Arterials exceed the 6% limit, naming the Dairy Road upgrade and its two miles outside the boundary. (15 minutes)
  - On the main county map, add a pointer from the Ridge Road Realignment label to its road and name the grey stub beside it as Fairgrounds Road. (12 minutes)
- **2 hours 25 minutes**. The road decisions, agency answers and funding warnings are sound and clearly explained. But federal guidance wants each urban area in one piece, and Fort Hatcher is drawn in two, so the District could return the package.
  - Join Harmony Lakes to the rest of Fort Hatcher with a strip along SR 646, then update the boundary file, road codes, block list, mileage, map and memo to match. (2 hours)
  - Correct the explanation, in memo and workbook, of why rural Minor Arterials exceed the 6% limit: name Dairy Road's two rural miles, and justify them or bring them inside the boundary. (15 minutes)
  - On the county map, attach the Ridge Road Realignment label to its road with a pointer, and name the nearby grey stub as Fairgrounds Road. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Fort Hatcher urban boundary is drawn as two separate pieces, with Harmony Lakes about a mile from the rest. Federal guidance, which the District's procedures say governs, requires one continuous area, so a link along SR 646 was needed. *(reasoning or advice)*
2. The memo blames SR 563 and Cooper Grade Road for rural Minor Arterials exceeding the 6% limit, but those two total only 5.5%. The unrequested upgrade of Dairy Road, with 2 miles left outside the boundary, tips it over and is not mentioned. *(reasoning or advice)*

Slips that would do no harm:

1. On the main county map, the "Ridge Rd Realignment (5)" label floats away from its road with no pointer. It sits beside an unlabelled grey stub that is actually Fairgrounds Road, so readers could take the wrong road for the realignment. *(layout or craft)*

The verdict: The road classes, agency answers and funding warnings are sound, clearly explained and consistent across the files. The main fault is a Fort Hatcher boundary in two separate pieces, which federal guidance does not allow; the memo also misexplains the one mileage share over its limit.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It answers every agency request with evidence-based reasons and warns towns which funded projects gain or lose federal eligibility, and what to do now. | Answers every agency request with a trip-based reason and tells each town plainly what happens to its roads and funded projects. | It answers every agency request with trip-based reasons and tells each town which roads and funded projects gain or lose federal eligibility. |
| What holds it back | The Fort Hatcher boundary is left in two separate pieces, which federal guidance does not allow, so the District could return it. | Fort Hatcher's boundary is drawn in two separate pieces, which the governing federal guidance does not allow, so it could be returned. | The Fort Hatcher boundary is drawn in two separate pieces, against governing federal guidance, so the District could return the package. |
| Why this grade | All four files are complete, follow the District's layout and make sound, well-explained road decisions. The split boundary needs fixing and one mileage explanation is incomplete, but both are quick repairs, and the split was openly flagged. | A complete, well-reasoned package that gets the hard calls right, including Lake Minette and the at-risk Shoreline Drive money. The split boundary needs a fix before federal review, and one mileage explanation leaves out Dairy Road. | Complete, well-reasoned package that catches the hard points, such as Lake Minette turning rural and Shoreline Drive losing funding. The split boundary and incomplete mileage explanation need fixing, but both are contained, and the split was openly flagged. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Boundary file: valid geometry, correct CRS and fields, areas 50.06 and 5.72 sq mi match; all 179 Fort Hatcher and 22 Arden Springs Census blocks inside
- Boundary\_Blocks: every added and dropped block agrees with the geometry; none missing or wrongly listed
- Segments: all 273 inventory segments present, 12 splits, mileposts and lengths add back; urban codes agree with the boundary file
- FA\_NEW, NHS\_NEW and CHANGE\_NOTE rules: no mismatches; eligible miles 241.6 to 265.9 confirmed
- Mileage sheet: all miles and shares recomputed and confirmed; rural Minor Arterial is 33.884 of 555.109 miles, 6.10%
- Explanation of the 6.1% share tested by removing roads: it does not hold, because Dairy Road and Hatcher Avenue are left out
- Requests: every agency request answered; traffic, trip, through-trip and driveway figures match the inventory, trip file and parkway memo
- TIP effects: Shoreline Drive, Spring Street, Airfield Road and Wilder Road Extension correct; the other ten projects are unaffected
- Memo: two pages, readable, figures match the workbook
- Map: one 11 x 17 sheet, class colours match the workbook; one label on the county view is misplaced

Inspector 2:

- Segments: all 273 inventory segments are present and 12 are split. Mileposts and lengths add back to the originals, and no inventory field changed except the owner, remarks and break-point names.
- Urban codes: I overlaid every segment on the submitted GeoJSON. All 285 URBAN\_NEW codes agree with the boundary file.
- FA\_NEW, NHS\_NEW and CHANGE\_NOTE: I recomputed Federal-aid status for every row with no mismatch. NHS status matches the current file. Every changed segment has a note and no unchanged one does.
- Boundary: all 179 Fort Hatcher and 22 Arden Springs census blocks are inside. The 21 added and 35 dropped blocks match my own list. Areas of 50.06 and 5.72 sq mi check, and the CRS, fields and one-feature-per-area rule are met.
- Mileage: I recomputed miles and shares for current and proposed, including LOC\_MI by block. All match, including rural Minor Arterial at 6.1% and Federal-aid miles of 241.6 to 265.9.
- Classes: I checked each changed and requested class against traffic, trip length, through share, driveways, the parkway memo and the Marlow email. All are supported.
- Requests: all 18 numbered agency requests, the Marlow request and the base-file notes are answered. The figures quoted agree with the inputs, apart from small roundings.
- TIP: I checked all 14 projects against the new eligibility. The four listed as affected are the right ones, and the Spring Street rural remainder of 0.54 mile is correct.
- Memo: it is two pages, its figures match the workbook, and it covers changes, unmet requests, TIP effects and next steps.
- Map: it is one 17 x 11 inch sheet with classes and boundaries drawn as in the workbook. One label on the county panel is misplaced.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO MARK. Open the Segments sheet, filter by ROAD\_ID or ROAD\_NAME, and read URBAN\_NEW, FC\_NEW, FA\_NEW and NHS\_NEW. Class codes: 2 Other Freeway or Expressway, 3 Other Principal Arterial, 4 Minor Arterial, 5 Major Collector, 6 Minor Collector, 7 Local. Boundary shape can be checked in any GeoJSON viewer that accepts EPSG:2237, or from the map and the Boundary\_Blocks sheet.
   - The work **agrees**
2. URBAN AREAS. Fort Hatcher: 58,417 people, code 32167. Arden Springs: 6,483 people in the urban area, code 99998. Lake Minette: 4,312 people, rural, code 99999. The legal basis is 23 U.S.C. 101(a): an urban area needs 5,000 people, and the adjusted boundary must hold at least the whole Census area.
   - The work **agrees**
3. REFERENCE BOUNDARY. Fort Hatcher Census area 44.5 sq mi, adjusted 53.7 sq mi. Arden Springs 5.4 sq mi, adjusted 5.7.<br>Blocks added to Fort Hatcher (34):<br>Enclosed holes: 121399603201016, 121399603202002, 121399604301008, 121399604301009.<br>Pasture corner inside Dairy Road: 121399604301019, 121399604301026, 121399604301027.<br>Link to Harmony Lakes along SR 646: 121399604201043, 121399604201044, 121399604202006, 121399604202007.<br>Airport and aviation park: 121399603302008, 121399603302009, 121399603302016, 121399603302017, 121399604301005, 121399604301006, 121399604301013, 121399604301014.<br>Link from core to airport: 121399603302007, 121399603302015, 121399604301004, 121399604301012.<br>Gulfline Distribution Center: 121399602202000, 121399602202001.<br>Keeping Veterans Parkway whole: 121399602201038, 121399602201039, 121399602201044, 121399604201032, 121399604201033, 121399604201034, 121399604201042.<br>Tanager Landing: 121399604101004, 121399604101012.<br>Added to Arden Springs: 121399602101001 (high school).<br>Dropped from the current boundary: the 15 Bexley Grove pasture blocks and all of the Lake Minette area.<br>Small differences in fill and link blocks are acceptable. The land under the Wilder Road Extension may be in or out. A worker may use one row of blocks for the Harmony Lakes link, or a strip around SR 646, as long as the polygon is single.
   - The work **differs, and the work is wrong**: Fort Hatcher is two pieces 1.03 miles apart; FHWA guidance requires one contiguous area. Dairy Road corner also left out.
4. CLASS CHANGES. Veterans Parkway 7 to 3. Hatcher Avenue 3 to 4. Cooper Grade Road and 9th Street West 5 to 4. Dairy Road 5 to 4. Lemon Street 7 to 4. Citrus Avenue 6 to 5. Ridge Road Realignment 7 to 5. Old Ridge Road 5 to 7. Bexley Grove Boulevard 6 to 7, as a dead-end stub with about 85 vehicles a day; leaving it as a rural Minor Collector is tolerable because it is not Federal-aid in either case. Every other segment keeps its class.
   - The work **agrees**
5. WHY DAIRY ROAD. It carries about 9,700 vehicles a day on four lanes, trips average 8.4 miles and about half are through trips. Existing urban Minor Arterials (College Drive, Sikes Avenue, Medical Center Drive) average 6.5 to 7 miles and about 40%. Existing urban Major Collectors average about 4 miles and 20%. With Cooper Grade Road it completes a ring between US 317 and SR 646.<br>WHY LEMON STREET. It has carried the eastbound half of the Sikes Avenue arterial since October 2022. Both halves of a one-way pair take the same class.
   - The work **agrees**
6. FEDERAL-AID CHANGES. Gains: Veterans Parkway, Lemon Street, Ridge Road Realignment, Citrus Avenue 0750-01, Airfield Road, Pinecrest Road, Harmony Boulevard, Depot Avenue, Grove Street, and the parts of CR 21 and Spring Street inside the Arden Springs boundary. Losses: Shoreline Drive, Bexley Grove Boulevard, Old Ridge Road. The rest of Citrus Avenue keeps its eligibility only because it is raised to Major Collector.
   - The work **agrees**
7. THE TWENTY REQUESTS. City of Fort Hatcher: 1 Veterans Parkway as Freeway or Expressway, no, class 3. 2 Hatcher Avenue stays Principal Arterial, no, class 4. 3 Palmetto Street, no. 4 9th Street West stays Major Collector, no. 5 Lime Street, no. 6 Magnolia Avenue Extension, not now. Hatcher County: 1 Cooper Grade Road, yes, and extended through the City. 2 Airfield Road, no class change needed. 3 Bexley Grove, no. 4 Wilder Road Extension, yes, as planned and unbuilt; FHWA guidance allows this for roads in an approved STIP. 5 Cross Prairie, no. 6 Tillman Road, no; its urban trips average 4 miles and 21% through. 7 Tanager Landing, yes. Lake Minette: 1 boundary, no. 2 Citrus Avenue, yes, and extended to SR 563. 3 Shoreline Drive, no. Arden Springs: 1 collector streets, no class change needed. 2 high school, yes. Marlow County: Cooper Grade Road match, yes. Bluff Road, no, with the mismatch explained.
   - The work **agrees**
8. TIP. Projects at risk: Shoreline Drive 462118-1 in full, and the part of Spring Street 463340-1 from the Arden Springs boundary to Ridge Road, about 0.54 mile. Acceptable ways forward: swap to state or local money; ask the District whether the limited federal allowance for rural Minor Collectors in places under 5,000 can be used; ask whether the money can be authorized while the 2014 approvals are still in effect; trim the Spring Street limits or pay for the last part locally. Stretching the boundary to Ridge Road only to protect funding is weak but earns partial credit if disclosed. Airfield Road 463004-1 is programmed now on an ineligible road and is cured by the new boundary.
   - The work **agrees**
9. MILEAGE CHECK. Reference proposed totals in centerline miles. Urban 384.8: class 3 21.8 (5.7%), class 4 45.1 (11.7%), class 5 32.7 (8.5%), class 6 45.4 (11.8%), class 7 239.9 (62.3%). Rural 546.7: class 3 25.0 (4.6%), class 4 30.7 (5.6%), class 5 65.2 (11.9%), class 6 73.5 (13.4%), class 7 352.2 (64.4%). Current urban total 281.6, current rural total 649.9. All recommended shares fall inside the District ranges. Accepting the City's freeway request would put class 2 at 2.8% against a ceiling of 2%, and raising Palmetto Street and Tillman Road on top of the right changes would put urban Minor Arterials at about 14.5% against 14%. Totals within about 5% are fine. This table has no criterion of its own; use it to confirm c4, c6 and c7.
   - The work **differs, and the work is wrong**: Totals are close, but rural Minor Arterial is 6.1%, over the limit, because the Dairy Road corner stays rural.

</details>

<details>
<summary>Complications built into the files</summary>

- Lake Minette is a 2020 Census urban area only because it has over 2,000 housing units (census\_urban\_areas\_2020.csv: population 4,312, housing units 2,480). Federal highway law needs 5,000 people. A professional makes it rural, even though the Town's letter cites the Census listing and a winter population of 9,600.
- Minor Collectors are Federal-aid highways when urban and are not when rural. The files never say this. It means the boundary decides funding. Airfield Road and the Arden Springs streets become eligible with no class change, while Shoreline Drive loses eligibility with a federal project in the TIP. The County and Arden Springs letters repeat the half-truth that Minor Collectors are never eligible.
- Cooper Grade Road changes name to 9th Street West inside the City. The County asks for its two sections and the City asks to keep the middle one lower. Only the road geometry, the trip file and the Marlow County email together show one continuous arterial.
- Palmetto Street has more traffic than Cooper Grade Road half a mile away, but its trips are short and local. Volume points one way and function the other. Function governs.
- Traffic and trip data for Hatcher Avenue in the inventory were gathered before Veterans Parkway opened. The after-opening memo shows the through route has moved. The two roads swap roles, but National Highway System status does not move with the class.
- Four changes are requested by nobody: Dairy Road, Lemon Street, and the swap between the Ridge Road realignment and Old Ridge Road. They appear only if the whole network is checked.
- The Census area for Fort Hatcher is in two pieces and has enclosed gaps, and several of its edges run down the centerlines of roads. The adjusted boundary must be one piece, with edge roads wholly inside, and segments split where it crosses them.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Fort Hatcher boundary is one connected shape that holds all its Census urban blocks and has no holes. | The GeoJSON Fort Hatcher feature is a single polygon with no interior rings. It contains all 179 blocks with UACE20 32167. Harmony Lakes, the detached Census piece to the east, is joined to the core along SR 646. The four enclosed non-urban blocks (golf course, water plant, stormwater lake, cemetery) are filled. Area is about 50 to 57 sq mi (reference 53.7). |
| c2 | 8 | Land outside the Census area is added or left out for the right reasons. | Five places in: the regional airport with its aviation park, Gulfline Distribution Center, Tanager Landing, Arden Springs High School, and the land that keeps Veterans Parkway whole at both ends. Four places out: Bexley Grove, Cross Prairie, the correctional institution, the wildlife area. Reasons are given. Leaving out the high school alone with a stated reason is acceptable. |
| c3 | 10 | Lake Minette becomes rural and Arden Springs becomes a small urban area. | All Lake Minette segments are coded 99999 and there is no Lake Minette polygon. The stated reason is that its 2020 Census population, 4,312, is under the 5,000 needed for an urban area in federal highway law, although the Census lists it and winter population is higher. Arden Springs is coded 99998 on the strength of its urban area population of 6,483, not the 4,902 in its city limits. |
| c4 | 8 | Veterans Parkway and Hatcher Avenue have the right classes from end to end. | Veterans Parkway is class 3 (Other Principal Arterial) on all 12 segments. It is not class 2, because it has at-grade junctions, signals and no interchanges. Hatcher Avenue is class 4 (Minor Arterial) on all 12 segments. The reason uses the after-opening evidence: traffic about halved to roughly 13,000, trucks 9% to 3%, through trips 47% to 37%. |
| c5 | 6 | National Highway System status is not changed by the reclassification and is named as a separate action. | NHS\_NEW is N on every Veterans Parkway segment and Y on every Hatcher Avenue segment. The memo or workbook says that moving the NHS designation needs its own request and federal approval. |
| c6 | 10 | Cooper Grade Road is Minor Arterial along its whole route, including the City's 9th Street West section. | All segments of roads 0410, 0411 and 0412 are class 4, from the Marlow County line to US 317. The City's request to keep 9th Street West at class 5 is turned down because the two are one continuous route, with trips of about 8 miles and about half of them through trips. The match with Marlow County's Minor Arterial at the line is noted. |
| c7 | 8 | Six other class requests are decided correctly, with reasons about function and not funding. | Declined: Palmetto Street (stays 5 despite 10,800 vehicles a day, because trips are 3 miles and 17% through), Tillman Road (stays 5), Lime Street (stays 7), Bluff Road (stays 6, because mine trucks turn south in Marlow County), Magnolia Avenue Extension (not in the TIP or STIP). Accepted: Wilder Road Extension as a planned Major Collector, on the Unbuilt sheet only. |
| c8 | 9 | Needed class changes that no agency asked for are found. | All four are made: Dairy Road 5 to 4 on all segments; Lemon Street 7 to 4, as the other half of the one-way pair with Sikes Avenue; Ridge Road Realignment 7 to 5; Old Ridge Road 5 to 7. |
| c9 | 6 | In Lake Minette, Citrus Avenue is raised for its full length and Shoreline Drive is not. | Citrus Avenue is class 5 on all four segments (0750-01, 0750-02, 0751-01, 0751-02), which carries it past the Town's request to SR 563. Shoreline Drive stays class 6, as a 640-vehicle loop with 5% through trips. |
| c10 | 8 | Federal-aid status is right for Minor Collectors, which depends on whether they are urban or rural. | FA\_NEW is Y for urban Minor Collectors and N for rural ones and for all Local roads. Check these as Y: Airfield Road, Pinecrest Road, Harmony Boulevard, Depot Avenue, Grove Street. Check these as N: Shoreline Drive, Bluff Road, Keene Road. Airfield Road and the Arden Springs streets stay class 6, with the explanation that becoming urban already makes them eligible. |
| c11 | 5 | The memo warns which federally funded TIP projects are put at risk by the new boundaries. | Names the Shoreline Drive project (462118-1, \$1,180,000, federal STBG, 2026/27), says the road loses eligibility, and offers a way forward such as a funding swap or early talks with the District. Also notes that the last half mile of the Spring Street project (463340-1), east of the urban boundary, is not eligible. |
| c12 | 5 | Segments agree with the boundary where it crosses or follows a road. | Segments crossed by the boundary are split into A and B parts with mileposts: on the reference boundary 0100-06, 0410-03, 0710-01, 0710-04, 0810-01, 0810-03 and 0910-03. Roads along the edge are wholly urban, such as all Dairy Road segments, Cooper Grade Road 0412-02 and Wilder Road 0530-06. A different sound boundary may split slightly different segments. |
| c13 | 4 | The map can be read and used at 11 x 17 without other documents. | One 11 x 17 page. Classes are easy to tell apart, new boundaries stand out, the main roads are labelled without overlaps, Fort Hatcher has a readable inset, and there is a legend, scale and north arrow. Urban and class information matches the workbook. |
| c14 | 5 | The memo tells each agency plainly what it gets, what it does not, and what happens next. | Two pages or fewer and readable by city staff. It tells the City that Minor Arterial status does not block the 9th Street West slow-streets plan and that Hatcher Avenue stays eligible for federal aid. It says nothing takes effect until TPO action, State submittal and federal (FHWA) approval. |

Fatal mistakes:

- The proposed boundary leaves out a substantial part of the Fort Hatcher or Arden Springs Census urban area. Federal law does not allow this, so the package could not be approved.
- There is no segment-by-segment table with a proposed class and urban code for the county inventory.
- The boundary file is missing, cannot be opened, or is so far out of position that it does not overlay the road file.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
