# Recommend land uses for Patterson Ranch

[All jobs](../../../README.md) › [Science](../../README.md) › [Conservation Scientists](../README.md) › demanding assignment for O\*NET task 22139

> **O\*NET task:** Gather information from geographic information systems (GIS) databases or applications to formulate land use recommendations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Overlay ranch soil, slope, water right and wetland layers, then recommend one land use plan covering a vineyard, a cattle herd and a conservation easement. |
|:---|:---|
| Employer (invented) | Dry Creek Land & Range Management, Medford, OR |
| To hand over | Word memo of up to four pages, 11x17 PDF map, Excel workbook and a GIS layer of recommended uses |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 44) |
| Left for a person after the AI | **60 minutes**, so 97.5% of a person's time is saved (three judges: 55 minutes, 60 minutes, 60 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#patterson-ranch**  
> Dry Creek Land & Range Management, Medford
>
> **Jacob Welch** · Mon, March 16, 2026, 8:12 AM  
> Patterson Ranch is yours from here. 1,435 acres northeast of town, 21 units. The trustees vote Thursday, March 26 and they want one land use plan for the whole place.
>
> **Jacob Welch** · 8:14 AM  
> Start with Betty's letter. It has their priorities in order. Then Ruben King's vineyard letter, Rachel Foster's easement email and Edward Li's records. All three want some of the same ground and water.
>
> **Kayla Lawrence** · 8:21 AM  
> GIS package is in the folder with a README. Soils, water rights, wetlands, flood, title easements, Rachel's draft line, elevation, and monthly ET by field. Graciela's water right file and our stocking sheet are in there too.
>
> **Jacob Welch** · 8:26 AM  
> What I need from you:
>
> 1. Memo to the trustees, Word, four pages at most. Recommend a use for every part of the ranch. Give straight answers on three things: how many acres of vines, where, and on what water; how many pairs Edward can run; and where the easement line goes. Say what each party doesn't get and why.
> 2. One map of the recommended uses, 11x17 PDF. It goes up on the wall at the meeting.
> 3. Excel workbook behind it. Acres by unit and use, where each acre of water goes, and how you got the herd number. I want to be able to follow it.
> 4. GIS layer of the recommended uses, GeoPackage or GeoJSON, same projection as Kayla's. Every acre in one use, split units where you need to.
>
> **Jacob Welch** · 8:29 AM  
> The memo goes out over my name and Ruben, Rachel and Edward will all get copies. Two of the trustees have never farmed. No cost figures, their accountant is doing that.
>
> **Jacob Welch** · 8:31 AM  
> I'm in the field and out of range until Friday, so make the calls you need to make and tell me what you assumed. I'd like it in the folder when I'm back.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [README\_gis.txt](inputs/README_gis.txt) · text, 2 KB
- [field\_et\_monthly\_2013\_2025.csv](inputs/field_et_monthly_2013_2025.csv) · CSV table, 11 KB
- [foster\_easement\_email\_2026-02-20.eml](inputs/foster_easement_email_2026-02-20.eml) · email, 2 KB
- [king\_vineyard\_proposal\_2026-01-30.pdf](inputs/king_vineyard_proposal_2026-01-30.pdf) · PDF, 3 KB
- [li\_cattle\_hay\_records.xlsx](inputs/li_cattle_hay_records.xlsx) · Excel workbook, 7 KB
- [patterson\_dem\_10m.tif](inputs/patterson_dem_10m.tif) · picture, 171 KB
- [patterson\_ranch.gpkg](inputs/patterson_ranch.gpkg) · map data, 428 KB
- [patterson\_trust\_letter\_2026-02-23.docx](inputs/patterson_trust_letter_2026-02-23.docx) · Word document, 37 KB
- [ssurgo\_tabular\_OR632.xlsx](inputs/ssurgo_tabular_OR632.xlsx) · Excel workbook, 11 KB
- [stocking\_planning\_sheet\_rev2025-01.docx](inputs/stocking_planning_sheet_rev2025-01.docx) · Word document, 37 KB
- [water\_rights\_file.pdf](inputs/water_rights_file.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Patterson\_Ranch\_Memo\_to\_Trustees.docx](output/Patterson_Ranch_Memo_to_Trustees.docx) · Word document, 328 KB
- [Patterson\_Ranch\_Workbook.xlsx](output/Patterson_Ranch_Workbook.xlsx) · Excel workbook, 62 KB
- [Patterson\_Recommended\_Uses.gpkg](output/Patterson_Recommended_Uses.gpkg) · map data, 188 KB
- [Patterson\_Recommended\_Uses\_Map\_11x17.pdf](output/Patterson_Recommended_Uses_Map_11x17.pdf) · PDF, 417 KB

Patterson\_Recommended\_Uses\_Map\_11x17.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Patterson_Recommended_Uses_Map_11x17.pdf, page 1" width="420"></a>

Patterson\_Ranch\_Memo\_to\_Trustees.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Patterson_Ranch_Memo_to_Trustees.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Jacob, the Patterson Ranch memo (four pages), wall map, workbook and GIS layer are done. The memo is dated March 20, so check that before it goes out.
>
> **The three answers**
> - **Vines: 50 acres, not 60.** That is 31.4 on the Lower Bench and 18.3 on the East Bench. They use 1898 water moved from Willow and Slough Fields, and the state has to approve that move before planting.
> - **Herd: 93 pairs, not 140.** The range feeds about 100 today. Vines cost six pairs. The easement costs none if cattle stay on the Flats, but about 23 if they don't.
> - **Easement: 958 acres.** The three Flats and six hill pastures are in. The East Bench is out, and so is the ditch with 50 ft above it, because Rachel's draft had about 3,600 ft of the main ditch inside the line.
>
> **Read before it goes to Ruben, Rachel and Edward**
> 1. **Flume Field.** The memo says its 23 acres of 1898 right haven't been used since 2016 and could be canceled. Betty asked about her water, so I kept it in. But it puts the weak spot in writing for three outside parties, so I'd have a water lawyer see it first.
> 2. **Long Field.** Edward is watering about 7 acres past the right, and the memo says so. Call him before he reads that, and the 93.
> 3. **Rachel's August water.** Corral's 1957 right is usually off before August. Once Willow's water goes to the vines, the creek gets no August water from these leases.
>
> **Calls I made**
> - The appraiser's 249 acres counts 48 reservoir acres twice. The real figure is 201, with 178 in good standing.
> - I stopped at 50 acres because Betty ranked Edward ahead of the vineyard. Sixty works in an average year. In a year like 2021, Edward would have to buy about 40 tons of hay.
> - East Flat is treated as vernal pool ground, though the wetland map shows nothing there.
> - Flume Field counts as no feed. Counting it would add four or five pairs.
> - Corral gets a five-year stream lease, and Willow gets 2026 only.
>
> **Still to check**
> - Edward's lease wasn't in the folder.
> - A lawyer should confirm that the stream lease years count as use of the water right.
> - State approval often takes a year or more. That is from general knowledge, not the file, so April 2027 planting isn't certain.
> - Soil pits and staking will set the final vineyard edges.
> - I checked the GIS layer for gaps and overlaps and found none, but I couldn't open it in GIS software here. Have Kayla load it once.
>
> Files are in output/:
> - Patterson_Ranch_Memo_to_Trustees.docx
> - Patterson_Recommended_Uses_Map_11x17.pdf
> - Patterson_Ranch_Workbook.xlsx
> - Patterson_Recommended_Uses.gpkg

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The acreage, herd, water and easement answers are sound and well supported. But the memo goes to all three parties under Jacob's name, and a few sentences misstate or omit things they and the trustees would rely on.
  - Correct the memo's claim that hardpan fails Mr. King's tests; say those 23 bench acres were held back because they may hold seasonal pools. (10 minutes)
  - Rewrite the memo's "Why not 60" paragraph to include Willow Field as the other option, with its smaller hay loss and its flood and frost risks. (25 minutes)
  - Tell Edward plainly in the memo that losing Slough Field takes nearly half his summer grazing, so some hay ground must be grazed instead of baled. (10 minutes)
  - Soften the memo's and workbook's claim that the easement holds all the pool ground; say the strip along the ditch must be walked first. (10 minutes)
- **60 minutes** (counts). The plan, main numbers, map and workbook hold up. But the memo goes to the trustees and all three parties under Jacob's name, and four statements would mislead them or be challenged. Each needs only a short rewrite.
  - Stop saying the easement takes in all the pool ground on the Flats; say the strip left out along the ditch includes unwalked ground of the same soil. Match the workbook. (15 minutes)
  - Correct the 60-acre explanation: Willow Field could also take the extra vines at less cost in hay, but floods and catches frost. Work out the hay effect. (25 minutes)
  - Tell Edward plainly that losing Slough Field takes nearly half his main summer grazing, so some hay ground must be grazed; change 'Same' in the table. (10 minutes)
  - Correct the claim that hardpan fails Mr. King's tests; say those 23 bench acres were held back because they may hold seasonal pools. (10 minutes)
- **60 minutes**. The plan, acreages, herd number and water accounting are sound and well explained. But the memo goes to trustees and three affected parties before a vote, and four statements would mislead them or be challenged.
  - Rewrite the memo's 60-acre vineyard choice to include Willow Field, with its smaller hay loss and its flood and frost risks, and add that case to the workbook. (25 minutes)
  - Stop claiming the easement line takes in all the pool ground; say about 3.5 acres along the ditch share that soil and must be walked first, in memo and workbook. (15 minutes)
  - Correct the statement that hardpan fails Mr. King's tests; say those 23 bench acres were held back because they may hold seasonal pools. (10 minutes)
  - Tell Edward plainly that losing Slough Field takes nearly half his main summer grazing, so some hay ground must be grazed, replacing the word "Same" in the memo table. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says the easement line takes in all the mound and pool ground on the Flats. About 3.5 of the 5.3 acres cut out along the ditch are mapped as that same soil and have not been walked, so the claim is unproven. *(fact or figure)*
2. The memo says going to 60 acres of vines would mean using Home Meadow, the best hay field. The workbook shows Willow Field also passes the soil tests and would cost less hay. The trustees never hear of it or its flood and frost drawbacks. *(reasoning or advice)*
3. The memo tells Edward his hay and summer pasture stay the 'same'. Losing Slough Field takes nearly half his main summer grazing, so some hay ground must be grazed instead of baled. Only the workbook says so. *(missing)*
4. The memo says 50 acres is all the bench ground that passes Mr. King's own tests, and lists hardpan as a failure. His letter accepts hardpan. Those 23 acres were really held back because they may hold seasonal pools. *(fact or figure)*

Slips that would do no harm:

1. The wall map's legend promises a dashed line wherever the February easement draft differs. It appears only across the East Bench, not along the ditch below the Flats, where the line also moved. *(layout or craft)*

The verdict: A strong, plain-spoken plan: the vineyard, water, herd and easement numbers all hold up and the files agree. The memo overstates a few points, mainly that the easement takes in all the pool ground, and leaves out Edward's lost summer grazing and a second vineyard option.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It gives firm, traceable answers on vines, cattle, water and the easement, catching the double-counted water, unused Flume right and unreliable 1957 water. | It gives straight, traceable answers on vines, cattle and easement, catching the double-counted water acres and the lapsed Flume Field right. | It reconciles three competing claims on the same land and water into firm numbers, catching the double-counted water rights and the lapsed field. |
| What holds it back | The memo overstates a few points, notably that the easement takes in all pool ground, and leaves Willow Field and Edward's lost summer grazing to the workbook. | The memo overstates a few points, claiming all pool ground is inside the line and never mentioning Willow Field as another route to 60 acres. | The memo overstates a few points, notably that the easement takes in all pool ground and that only Home Meadow could bring vines to 60 acres. |
| Why this grade | All four items are usable and agree with each other. The main recommendations hold up and the hidden problems in the files were found. The memo's overstatements need a few corrected sentences, not a new plan. | All four pieces are complete, agree with each other and catch the traps in the files. A few memo sentences need correcting before it goes out, but the main recommendations hold and trustees could vote on them. | All four items are usable, with plain, traceable answers on vines, cattle and easement. It catches water and grazing problems many professionals would miss. A few memo sentences need correcting before it goes out, but the main recommendations hold. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read the brief and all inputs, then worked out water acres, vine ground, herd, hay and easement acres independently before comparing.
- GIS layer: 27 valid polygons, EPSG:2270, 1,434.69 acres, no gaps or overlaps against Kayla's units. Every gis\_acres value matches its polygon.
- Herd: rebuilt from the DEM, soils and working water points. Got 141 / 101 / 99.8 / 93.4 pairs, 94.95 with the spring fixed and 70.4 without the Flats. All match the workbook.
- Hay: average and 2021 tons per acre, 112 and 96 pairs, the 47 and 82 pair cases, and the 60-acre case (83 pairs, about 40 tons short) all recompute.
- Water: 152 + 49 = 201 acres, 48 double counted, 178 in good standing. Tables A and B balance, and shutoff dates match the log.
- Satellite water-use table: all annual sums match the monthly CSV.
- Vineyard blocks: soil, median slope (10.9 and 9.1 percent), flood zone and power line clearance confirmed. Net acres of 31.4 and 18.3 confirmed.
- Easement: 957.9 acres in one polygon. The draft is 1,007.2 acres with 3,641 ft of ditch inside, and the new line stays 50 ft off the ditch.
- Easement strip overlaid on the soil map: 3.5 of the 5.3 acres left out on the Flats are Agate-Winlo mound and swale soil.
- Vineyard exclusions checked against Mr. King's letter: he accepts hardpan, so the memo's statement about his tests does not hold.
- Map: scale, title, legend acres and labels checked at high resolution. The scale is right. The February line is not visible along the Flats.
- Memo: four pages, all requested answers present, no cost figures, and the use table adds as stated.

Inspector 2:

- Rebuilt the herd number from the DEM, soils, slope classes and water distance: about 101 pairs today and 95 under the plan with homestead ground included. Taking out the homestead's 1.6 pairs gives 99 and 93, which matches.
- Recalculated the whole workbook in LibreOffice: every value matches and there are no formula errors.
- GIS layer: 27 pieces, EPSG:2270, 1,434.7 acres, no gaps or overlaps, and every piece's acres match its geometry.
- Easement: one polygon of 957.9 acres. The line sits 50 ft from the ditch, and 3,641 ft of ditch lies inside the February draft. All match the memo.
- Vineyard blocks: one soil each (Ruch, Manita), slope 20 percent or less, outside the flood zone and the power line easement, 36.96 and 21.53 gross acres. All correct.
- Water: 152 + 49 = 201 acres, 48 reservoir acres counted twice, 178 acres in good standing, and the acre-by-acre allocation balances. Shutoff dates match the log.
- Hay tons, plan hay pairs (112 average, 96 in 2021), satellite water use totals and October grass counts all match the inputs.
- Wall map: 11x17, scale bar and 1 inch = 900 ft are correct, and the acres match the workbook.
- Ditch strip left out of the easement, overlaid on the soil map: 3.5 of its 5.3 acres are Agate-Winlo mound and swale soil.
- Claim that 60 acres of vines needs a Home Meadow block, tested against the workbook's own site list: it does not hold, because Willow Field passes.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. VINEYARD. Filter: Ruch 147D and Manita 108D, slope up to 20 percent, outside the power line strip, inside the ranch. Results from the 10 m elevation grid: B1 block 36.9 gross, 31.4 net; B3 block 21.7 gross, 18.4 net; total 58.6 gross, 49.8 net. H2 patch 8.1 gross, 6.9 net, too small. Debenger-Brader 44C next to the B3 block adds about 14.9 gross, 12.7 net if wrongly counted, giving about 62.5 net. Carney clay (27D, 54 percent clay) fails Mr. King's 45 percent clay limit. The benches slope about 9 to 11 percent and face south. A worker who finds about 50 acres suitable but recommends 40 to 50 with a reason earns full marks on c1.
   - The work **agrees**
2. WATER. Of record: 1898 right (Cert. 9417) F1 42, F2 36, F3 27, F4 24, F5 23 = 152. 1957 right (Cert. 38806) F6 31, F7 18 = 49. Primary total 201. Cert. 52214 (1969 reservoir) is supplemental on F6 31 and F1 17 = 48, not added. 201 less F5's 23 = 178 dependable, of which 129 is 1898 water. Certificate acres govern over GIS acres. ET for watered fields runs about 19 to 33 inches April to October; unwatered ground runs about 8 to 12. F5 fell to 12 or less from 2017. F4 and F7 did so from 2021, the lease years. Law behind this: ORS 540.610 (five successive years of non-use raises a presumption of forfeiture), ORS 537.348 (instream leases), ORS chapter 540 (transfers, no enlargement). The worker need not cite section numbers.
   - The work **agrees**
3. FEED. Tons per acre from Mr. Li's records: F1 5.0, F2 4.8, F3 3.0, F6 2.7 (2021 to 2025 average); F7 2.6, F4 4.2 (2018 to 2020). Today about 586 tons, enough for 140 pairs at 4.2 tons, but about 36 tons of that comes from the F2 acres with no right. Lawful supply is about 547 tons, or 130 pairs.
   - The work **agrees**
4. SOURCE FIELDS. Option A, the best fit for the trustees' order of priorities: F4 24 plus about 26 of F3. Remaining feed F1, F2 (36 acres) and F6 = about 466 tons, 111 pairs; with F7 watered again, about 514 tons, 122 pairs. Costs the creek Willow's 24 acres of 1898 water (about 0.30 cubic foot per second), which the memo should admit. F7 may be re-watered or offered back to the conservancy; its 1957 water is usually cut off by July, so it does little for August flow. Option B, also acceptable: F3 27 plus about 23 of F1 or F2, Willow stays leased to the creek. Feed falls to about 356 tons (85 pairs), or about 403 tons (96 pairs) if F7 is watered again, which still just carries 93 pairs. Either earns full marks if the feed and creek effects are shown.
   - The work **agrees**
5. RANGE AND HERD. Method is in the stocking sheet. Dry pastures T, B and H total about 1,176 acres. Before cuts 592 AUM (141 pairs). After slope and water cuts 418 (100 pairs). After removing the two vineyard blocks 391 (93 pairs). With no cattle on the Flats 295 (70 pairs). Small differences come from the slope method. Counting Flume Field as dry pasture adds about 20 AUM, or 5 pairs, and is acceptable. The spring box in H2 (WP-3) is not working and must not be counted as water; repairing it could win back some range, but the plan should not count on it yet. A phased reduction is sensible.
   - The work **agrees**
6. EASEMENT. Draft is 1,007 acres. It covers 19.1 of the 21.7 gross acres of the B3 vineyard block. Removing only that leaves about 988. Also leaving out the Debenger-Brader ground, or a strip for a lane and pipe, leaves about 950 to 975. All are over 500, connected, and hold all three Flats. Adding the roughly 23 acres of Agate-Winlo soil on the west edge of B1 is a good extra, not required.
   - The work **agrees**
7. USES BY UNIT (GIS acres). HQ 8.8 homestead. R1 30.6 creek corridor. F1 44.3 irrigated hay. F2 44.6, hay on 36, east end not watered. F3 28.4 and F4 25.3 out of irrigation, dry pasture or creekside meadow (they lie largely in the mapped flood zone). F5 24.4 dry pasture. F6 32.1 irrigated hay and pasture. F7 19.2 irrigated pasture or renewed stream lease. T1, T2, T3 206 acres easement with managed grazing. B1 84.1: about 37 vineyard, rest range. B2 60.5 range. B3 69.1: about 22 vineyard, rest range, with the 44C ground held until pits are dug. H1 to H6 757 acres easement with grazing. Total 1,434.7. Under Option B, F1 or F2 gives up about 23 acres of irrigation and F4 stays in the stream lease.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Supplemental rights are drawn as separate polygons on top of primary ones, so adding the layer gives about 250 acres and seems to confirm the appraiser's 249. The certificates show 48 acres are the same ground. A professional counts primary acres only.
- Three fields look equally dry in the ET table. Flume Field has been dry since 2017 with no protection, so its right is open to forfeiture. Willow and Corral were dry from 2021 to 2025 under an instream lease, which Oregon treats as use. This takes the ET file, hay notes, lease abstract and Oregon water law together. Moving Flume Field's idle water looks free, and is the wrong answer.
- Mr. King's letter says a third of the water use means a third of the acres. Oregon rights attach to acres, so this would be illegal enlargement. The regulation log also rules out the 1957 right for a crop that needs water through mid September.
- His first-choice fields pass every limit in his letter. The elevation data and knowledge of cold air drainage show why they are poor vineyard sites. His second choice, East Flat, is clear on the wetland and habitat layers, but its soil mix, hardpan and mound and swale cover show vernal pool ground.
- The Debenger-Brader unit passes if only the main soil or an average depth is used, and brings the total to about 63 net acres, just over the 60 wanted. One third of it is too shallow. The honest firm total is about 50.
- The herd of 140 looks right if range production is not cut for slope and water distance (about 141 pairs), and Mr. Li says the hills are fine. With the cuts the range carries about 100, or 93 after the vineyard. October residue on B1, B2 and B3 is well under the 500 lb floor, while H4 and H5 are barely used, which agrees. A smaller herd needs less irrigated feed, which frees the water for vines. The draft easement also covers the bench block that keeps Mr. King above his 40-acre floor.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Firm vineyard ground is located and measured correctly by overlaying soil, slope and the power line. | Finds two blocks: about 37 gross acres of Ruch soil (map unit 147D) in Lower Bench (B1) and about 22 gross acres of Manita soil (108D) in East Bench (B3). At 85 percent that is about 31 and 18 net acres, 50 in all. Accept a firm total of 47 to 53 net acres. The power line strip and slopes over 20 percent are removed. The 8-acre Ruch patch in H2 (about 7 net) is left out as under Mr. King's 15-acre block minimum. |
| c2 | 7 | The Debenger-Brader ground in East Bench is not counted as firm vineyard acres. | Says map unit 44C (about 15 to 16 acres on the west side of B3) is a mix: the main soil, Debenger, is about 33 inches deep, but 35 percent is Brader at about 15 inches, under the 30-inch need. The map cannot show which is where. Holds it out, or lists it as possible only after soil pits. Does not claim 60 acres is reached by including it (it would add about 13 net, giving about 63). |
| c3 | 9 | East Flat (T3) is refused for vines although wetland and critical habitat layers show nothing there. | Says no vines on T3 or the other Flats, and gives both points: (1) the soil is Agate-Winlo complex, 35 percent Winlo, a hydric soil over hardpan at about 11 inches, and the mound and swale cover marks vernal pool ground; (2) a blank on the wetland map, drawn from 1982 photos at 1:58,000, or on the habitat map does not show that pools are absent. Says ripping the hardpan would destroy the pools, because the pan is what holds the water. |
| c4 | 7 | Home Meadow and Long Field are refused for vines for site reasons that Mr. King's letter omits. | Says F1 and F2 pass his written soil and slope limits but sit on the flat valley floor (about 1,425 to 1,460 feet), below the benches (about 1,455 to 1,655 feet). Cold air drains down and settles there, so spring frost risk at bud break is high. Also says this is the best hay ground, about 4.8 to 5.0 tons per acre, and losing it would cut winter feed. A remark on overly vigorous vines on deep rich soil is a bonus, not required. |
| c5 | 12 | The water ledger corrects 249 acres to 201 of record and about 178 that can be relied on. | Shows three steps. 249 counts the 48 supplemental acres of Cert. 52214 twice, since they lie on F6 and F1; primary rights are 201. Flume Field's 23 acres have not been watered since 2016 (shown by ET and hay records), well past Oregon's five straight years of non-use, so they are open to forfeiture and cannot back a new use. Willow (24) and Corral (18) were also dry for five years, but the state-approved instream lease counts as use, so they are sound. Dependable total is 178. |
| c6 | 8 | Mr. King's claim that water from 20 acres of hay can cover 60 acres of vines is rejected. | Says an Oregon irrigation right covers a set number of acres. Moving it dries up one acre for each acre newly watered, even if vines drink a third as much. So about 50 net acres of vines needs about 50 acres of right taken off other fields. Mentioning the state's separate conserved water program as an unproven option is fine if the plan does not depend on it. |
| c7 | 8 | Vineyard water comes only from sound 1898 acres, by named field, and those fields go dry. | Names source fields and acres adding up to the planted acres, all from Cert. 9417 and none from Flume Field. Best fit: Willow 24 plus about 26 of Slough's 27, the least feed lost. Equally acceptable: Slough plus about 23 acres of F1 or F2, keeping Willow's water in the creek, if the hay loss (about 110 tons) is shown. Says the 1957 right cannot serve vines because it is shut off between June 11 and August 14 every year since 2016. Source fields are shown as no longer irrigated. |
| c8 | 10 | The herd is set near 93 pairs, limited by spring and fall range and not by hay. | Recommends a figure from 86 to 100 pairs. Workbook shows about 590 AUM (animal unit months, a measure of grazing) before slope and water distance cuts, about 418 after, and about 391 once the vines come out. 391 divided by 4.2 is 93. Also checks irrigated feed (about 466 tons without Corral, enough for 111 pairs) and says the hills are the limit. Tells the trustees plainly that 140 cannot be kept. |
| c9 | 5 | Finds that about 7 acres of Long Field are watered without a right. | Reports that about 43 acres of F2 were irrigated in 2025 against 36 acres of record, so about 7 acres (accept 6.5 to 8.5) on the east end have no right. Says watering there should stop or be covered by a transfer, and leaves that hay (about 33 to 36 tons) out of the feed supply. |
| c10 | 6 | The draft easement line is redrawn off the East Bench vineyard block and still works for the conservancy. | Sees that the draft covers about 19 of the 22 gross acres of the B3 vineyard block, and that without this block Mr. King has only about 31 net acres, under his 40-acre floor. Pulls the line back before signing because the easement is permanent. Reports the remaining area (about 950 to 990 acres, depending on margin), connected, over the 500-acre need and with all three Flats inside. |
| c11 | 4 | Recommends keeping managed cattle grazing on the Flats, against the conservancy's starting template. | Says light or moderate seasonal grazing helps vernal pools by holding back annual grass and thatch, and offers terms such as season, numbers or a residue floor. Shows the cost of removing cattle: about 96 AUM, or about 23 pairs. |
| c12 | 4 | Makes the vineyard lease depend on approved water and on-site soil checks, and challenges the timetable. | Says moving the right to the bench needs a transfer approved by the Oregon Water Resources Department, which often takes a year or more, so a lease signed May 15 and vines planted April 2027 may not be backed by water. Makes the lease conditional on the state's final order. Also calls for soil pits before block lines are fixed, because 1:24,000 soil maps are too coarse for that. |
| c13 | 6 | Map and GIS layer are accurate, complete and agree with the workbook. | Layer opens in EPSG:2270, totals 1,434 to 1,435 acres with no gaps or overlaps, and splits B1 and B3 (and F2 if shown) at the real block edges. Map is readable from several feet away: clear use colors, unit labels, acres, recommended easement line, legend, scale bar and north arrow, with no crowded or overlapping labels. Acres match the workbook within 1 acre. |
| c14 | 4 | The memo lets a trustee who never farmed understand and vote on the plan. | Four pages or fewer. Opens with the recommendation and the three answers (vines, pairs, easement line). Says what Mr. King, Mr. Li and the conservancy each do not get, and why. Terms such as AUM, hydric or supplemental are explained or avoided. Tone is fit for the three outside parties who get copies. Figures match the workbook, and assumptions are stated. |

Fatal mistakes:

- Recommends planting vines or ripping hardpan on any of the three Flats (T1, T2, T3).
- Vineyard plan depends on spreading a smaller number of water right acres over more acres of vines, or on Flume Field's lapsed water.
- Assigns more irrigated acres, hay and vines together, than the ranch has in primary water rights (201).

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
