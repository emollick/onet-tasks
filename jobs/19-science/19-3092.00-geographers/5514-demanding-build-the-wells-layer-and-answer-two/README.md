# Build the wells layer and answer two requests

[All jobs](../../../README.md) › [Science](../../README.md) › [Geographers](../README.md) › demanding assignment for O\*NET task 5514

> **O\*NET task:** Provide geographical information systems support to the private and public sectors.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Combine six conflicting sources into one map layer of water wells, then use it to answer a stormwater agency and a shipping terminal. |
|:---|:---|
| Employer (invented) | Harbor Plain Water Users Association, Los Angeles, CA |
| To hand over | GeoPackage, Excel workbook, two reply letters and a one-page memo (Word) |
| Time a person needs from scratch | **48 hours** (three estimates: 40, 48, 54) |
| Left for a person after the AI | **50 minutes**, so 98.3% of a person's time is saved (three judges: 45 minutes, 50 minutes, 50 minutes) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Susan Sorensen, GIS and Records Manager  
> **To:** GIS Analyst  
> **Date:** Monday, January 12, 2026  
> **Subject:** Wells layer, and replies to DLSA and Cerritos Slip
>
> I need one wells layer out of everything we hold, and I need two outside requests answered from it. Everything goes out over my signature, so I want it finished, not nearly finished.
>
> Today our well information is spread over the old card index, the field visits, the 2019 survey, the members' own lists, the county permits and the water-level file. Nobody has ever put them together. The control sheet and the projected sections are there for you to use. GIS Data Standard 3 says how the layer is built and who may have what. Follow it.
>
> Send me these five files by noon on Wednesday, January 21:
>
> 1. **The wells layer**, GeoPackage, built to the standard.
> 2. **A workbook (.xlsx)** with the full well register, a sheet showing which well every card, visit, survey point, list entry and permit belongs to, and a sheet of the decisions you made where sources disagreed. If somebody questions a well in two years, I want to find the answer there without calling you.
> 3. **Reply to Danielle Lewis at DLSA**, Word, ready for me to sign, with her table in it. She asks whether each of six sites is clear. Answer her site by site.
> 4. **Reply to Beatriz Esposito at Cerritos Slip Terminals**, Word, ready for me to sign, with her table in it. Answer every question she asks, in terms she can budget from.
> 5. **A memo to me**, Word, one page. Tell me what you are sure of, what you are not, and what I should know before I sign.
>
> One more thing for the memo. Kimberly Alvarado has the crew and the survey-grade GPS rover for one day, Tuesday, February 3. She can make six stops, no more. Tell me which wells she should go to, in order, and what each stop will settle.
>
> Keep each letter to one page plus its table. Both readers will act on what we tell them, so the letters should say plainly what we know and what we don't. I don't want to be explaining them on the phone.
>
> Susan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DLSA\_drywell\_sites\_R2.dxf](inputs/DLSA_drywell_sites_R2.dxf) · CAD drawing (DXF), 22 KB
- [GIS\_data\_standard\_3.docx](inputs/GIS_data_standard_3.docx) · Word document, 37 KB
- [control\_and\_bench\_marks.pdf](inputs/control_and_bench_marks.pdf) · PDF, 4 KB
- [county\_well\_permits\_extract.csv](inputs/county_well_permits_extract.csv) · CSV table, 3 KB
- [field\_visits\_2023-2025.xlsx](inputs/field_visits_2023-2025.xlsx) · Excel workbook, 10 KB
- [member\_well\_lists\_2025.xlsx](inputs/member_well_lists_2025.xlsx) · Excel workbook, 13 KB
- [projected\_sections.geojson](inputs/projected_sections.geojson) · map data, 14 KB
- [request\_Cerritos\_Slip\_2026-01-08.eml](inputs/request_Cerritos_Slip_2026-01-08.eml) · email, 1 KB
- [request\_DLSA\_2026-01-07.eml](inputs/request_DLSA_2026-01-07.eml) · email, 1 KB
- [water\_levels\_2025.csv](inputs/water_levels_2025.csv) · CSV table, 4 KB
- [well\_card\_index.xlsx](inputs/well_card_index.xlsx) · Excel workbook, 15 KB
- [wellhead\_survey\_2019.pdf](inputs/wellhead_survey_2019.pdf) · PDF, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HPWUA\_well\_register.xlsx](output/HPWUA_well_register.xlsx) · Excel workbook, 81 KB
- [HPWUA\_wells.gpkg](output/HPWUA_wells.gpkg) · map data, 92 KB
- [Letter\_Cerritos\_Slip\_groundwater.docx](output/Letter_Cerritos_Slip_groundwater.docx) · Word document, 40 KB
- [Letter\_DLSA\_drywell\_sites.docx](output/Letter_DLSA_drywell_sites.docx) · Word document, 39 KB
- [Memo\_wells\_and\_replies.docx](output/Memo_wells_and_replies.docx) · Word document, 38 KB

Letter\_Cerritos\_Slip\_groundwater.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Letter_Cerritos_Slip_groundwater.docx, page 1" width="300"></a>

Letter\_DLSA\_drywell\_sites.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Letter_DLSA_drywell_sites.docx, page 1" width="300"></a>

Memo\_wells\_and\_replies.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="Memo_wells_and_replies.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Susan,
>
> All five files are finished. Please make the three checks below before you sign the letters.
>
> **The answers**
> - **DLSA:** DL-2 and DL-5 are clear. DL-1 and DL-4 each have a well inside 500 feet that was never destroyed. DL-3 and DL-6 can't be cleared until someone finds an old well near each. Danielle needs three sites and has two today.
> - **Cerritos Slip:** Eighteen wells within half a mile have a fall 2025 level. Twelve stand below sea level, three stand above, and three can't be called until they are surveyed.
> - **Wells layer:** It holds 115 wells, one record each.
>
> **Before you sign**
> 1. **Pull cards 142 to 144 from the steel cabinet.** They are missing from the typed index. If one is a well within 500 feet of DL-2 or DL-5, the DLSA letter is wrong.
> 2. **Check the sea level figure, 2.6 feet NAVD88.** Nothing in our files gives it. I used NOAA's figure for the Los Angeles tide station (9410660) from general knowledge and could not look it up here. The control sheet supports it to about 0.1 foot. Using zero instead would put four wells on the wrong side.
> 3. **Ask Harbor Plain Municipal whether well L-02 is in service.** The Cerritos table gives coordinates for the observation well in the L-02 yard. If L-02 is an active supply well, take them out.
>
> **What the letters commit you to**
> - Both letters promise results by Friday, February 6, after Kimberly's survey on February 3. Her six stops are in the memo, in order.
> - Cerritos Slip has no data sharing agreement, so the two active public supply wells in its table are shown by section only. Their being listed still tells Beatriz they are within half a mile.
>
> **Handling the files**
> - Keep the layer and the workbook inside the Association, because both show public supply well positions.
> - I checked the layer's structure and contents, but had no GIS program here to open it in. Please load it once before you file it.
>
> Files are in `/work/output/`:
> - HPWUA_wells.gpkg
> - HPWUA_well_register.xlsx
> - Letter_DLSA_drywell_sites.docx
> - Letter_Cerritos_Slip_groundwater.docx
> - Memo_wells_and_replies.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The distances, well matches and water levels hold up, and both letters answer plainly. Two quick checks the author flagged could still change a letter, and six records lack former names the Association's standard requires.
  - Pull missing cards 142 to 144 from the steel cabinet and confirm none is a well within 500 feet of the two sites called clear. (15 minutes)
  - Ask Harbor Plain Municipal whether well L-02 is an active supply well; if so, remove the neighboring observation well's coordinates and number from the Cerritos letter. (15 minutes)
  - Add the earlier owners' names for the six wells that changed hands to the layer and register, so a search on an old name finds the right well. (15 minutes)
- **50 minutes** (counts). The answers are sound and the letters well written. But a drilling rig and protected well locations depend on facts the files could not settle. The author says so, and three short checks should come before signing.
  - Pull missing cards 142 to 144 from the steel cabinet and confirm none is a well within 500 feet of the two sites called clear. (30 minutes)
  - Ask Harbor Plain Municipal whether well L-02 is an active drinking water well; if so, remove the neighboring observation well's coordinates and number from the Cerritos letter. (15 minutes)
  - Look up the official sea level figure for the Los Angeles tide station and confirm the 2.6 feet used in the Cerritos letter. (5 minutes)
- **50 minutes**. The answers are sound and the letters are clear and ready in form. But readers will order a rig and set budgets on them, and three facts they rest on were left for someone at the office to confirm.
  - Pull the three index cards missing from the typed list and confirm none is a well near the two drywell sites the letter calls clear. (20 minutes)
  - Ask Harbor Plain Municipal whether well L-02 is in service; if so, remove the neighboring observation well's coordinates from the Cerritos letter. (10 minutes)
  - Look up the official tide station figure to confirm sea level is 2.6 feet, since the sampling advice for four wells depends on it. (5 minutes)
  - Add the earlier owners and their well names for six wells that changed hands, in both the map layer and the register. (15 minutes)

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. For six wells that changed hands, the layer and register drop the earlier owner and attach that owner's well name to the new one. A search for "Pacific Creosoting No. 1" misses the right well. The old names appear only on the Source match sheet. *(missing)*
2. The decisions sheet says the ground-settlement model matches surveyed wells to about 0.1 foot, citing three. It omits well WJ-9, near the center of the sinking area, where the model is about 1.1 feet off. No letter answer changes. *(reasoning or advice)*
3. The old well near site DL-3 is said to plot 692 feet away by an unrecorded method. That point is simply the center of its 40-acre tract, about a quarter of which lies within 500 feet. The "not confirmed" answer is still right. *(reasoning or advice)*

The verdict: Strong, dependable work: the 115-well layer, both letters and the survey plan reach the right answers and say plainly what is uncertain. The faults are small record-keeping gaps, mainly former owners' names left out and one unfavorable check not disclosed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It catches the hidden faults in the records, such as shifted GPS positions, mixed height systems and a misattributed destruction permit, so both letters give safe answers. | It catches the hidden traps in the records, such as shifted GPS days, wrong height datums and a misattributed destruction permit, and gives safe, plain answers. | It catches the hidden traps in the records and turns them into plain, dependable answers for each site and each well. |
| What holds it back | Earlier owners' well names are missing from the layer and register for six wells, so searching an old name can miss the right well. | Six wells that changed hands lose their earlier owner names in the layer and register, so searching an old name can miss the right well. | Earlier owners' names are missing from the layer for six wells, so searching an old name can mislead. |
| Why this grade | All five files are there, and every site and well answer holds up. The letters say plainly what is known and unknown, protected locations are withheld, and decisions are traceable. Most professionals would miss at least one trap. | All five files are complete and usable. Both letters give correct, cautious answers that readers can act on, protected well locations stay protected, and every decision is traceable. The remaining slips change no answer. Most professionals would miss several traps. | All five files are there and the answers to both outside readers hold up. It corrected faulty GPS readings, protected restricted well locations and stated its doubts plainly. Most professionals would miss at least one of these; the remaining slips change no answer. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- GeoPackage: one point layer named wells, EPSG:2229, 115 records. Geometry equals E\_FT/N\_FT, all Standard 3 fields are present, the integrity check passes, and every shared field matches the workbook Register.
- Well count rebuilt from sources: 85 cards less 1 never drilled and 6 duplicates gives 78, plus 37 wells not on cards, gives 115. Status, position class and public supply counts agree.
- Card coordinates: applied the workbook's printed Zone 7 to Zone 5 formula to all cards. Parcel-map cards land 2 to 29 ft from survey or GPS, and quad-sheet cards 17 to 96 ft, as stated.
- GPS unit B: the 18 visits of March 11 to 14, 2024 were about 272 to 275 ft too far east and were corrected. Other visits match their wells.
- Day 3 survey heights: ellipsoid values correctly converted to NAVD88 for all five wells.
- DLSA distances from the R2 polygons: 197, 333, 129, 661, 692, 291, 307, 237, 561 and 478 ft all reproduce. R1 was correctly ignored. The site answers follow from the permits and visits.
- Permit matching: the expired 5G1 permit, 19G3 rather than 19G1 in 2017, and 11L1 at Block 5 all check on casing, depth and year.
- Cerritos half-mile test: 18 wells with a fall level are inside 2,640 ft, and South 2 is outside at 2,791 ft. All reproduce.
- Water elevations: all fall values recomputed, including the CST-5 rebuild, the CST-6 null and the Well 11 October 28 static reading. The split of 12 below, 3 above and 3 uncertain holds, and the April readings agree.
- Sea level of 2.6 ft NAVD88 agrees with the published figure for the Los Angeles tide station as I know it.
- Data sharing rule: the Cerritos letter gives no coordinates, State number or distance for Well 11 or L-07.
- Source match sheet: all cards, visits, survey points, list entries and permits are present and assigned to the right well.
- Page images: each letter is one page plus its table, the memo is one page, and nothing is cut off or overlapping.
- ALT\_IDS against the cards: earlier owners' names for transferred wells are missing on several records (see the mistake).

Inspector 2:

- Converted all pre-1992 cards from Zone 7 to Zone 5 with my own four-parameter fit to the CB-1 marks: register positions agree, and tract letters check except the cards the Decisions sheet explains.
- Unit B shift of March 11-14, 2024: daily check shots show 272-275 ft east. The corrected visits match the register.
- Day 3 survey heights: confirmed as ellipsoid heights. The converted NAVD88 values are right.
- Distances to all six R2 boundaries recomputed from the DXF: every distance in the DLSA table matches. The clear and not-clear answers hold.
- Permits against cards: 5G1 expired, WD-17-0302 fits 19G3 and not 19G1, and WD-22-0129 covers all three MW-4 casings. All handled correctly.
- Cerritos half-mile test recomputed: 18 wells with a fall 2025 level are inside, and South 2 is outside at 2,791 ft.
- Fall 2025 water elevations recomputed, including the CST-5 rebuild, the CST-6 cut-down and Well 11's October 28 reading: 12 below, 3 above, 3 cannot say. April agrees.
- Sea level of 2.6 ft NAVD88: agrees with what I know of the Los Angeles tide station.
- GeoPackage: EPSG:2229, one point layer, 115 unique records, all required fields, geometry equal to E\_FT and N\_FT, and contents identical to the workbook.
- Source match sheet: 85 cards, 36 visits, 52 survey points, 70 list entries and 28 permits are all present and correctly assigned.
- Data release rule: Well 11 and L-07 are shown by section only, with State numbers withheld. The L-02 obs question is raised in the memo.
- Page images: each letter is one page plus its table, the memo is one page, and nothing is cut off or overlapping.
- Digit-swap reading of cards 132 and 171: only the stated easting swap puts each in its own tract.
- Settlement model in D-07 tested against wells with both a levelled card and a 2019 survey: fits at 26H1, 21M1 and 4D1, misses by about 1.1 ft at 33K1.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Card coordinates before 1992 are NAD27 California Zone 7 (EPSG:26799). Convert them to NAD83 Zone 5 (EPSG:2229) and check on the eight control marks; common software agrees within about 3 ft. Best source order: 2019 survey, then good GPS, then corrected Unit B GPS, then cards scaled from parcel maps (about 20 ft), then cards scaled from USGS sheets (about 40 to 100 ft), then tract centers (up to about 930 ft). NAVD88 is the 1929 datum plus 2.5 ft. Water elevation is the reference point elevation minus depth to water. REGISTER. 115 wells: 28 ACTIVE, 26 MONITORING, 11 IDLE, 28 ABANDONED, 22 DESTROYED. Small differences between IDLE, ACTIVE and ABANDONED are acceptable. DESTROYED must be the 22 casings with a finaled permit: 05G002, 11L001, 19G003, 24F001 to 003, 32J001, 16C001, 29D001, 02F001, 35K001, 05C001, 07N002, 13Q001, 04N001 and 04P001 in T4S R13W; 12J001, 13Q001 and 36K001 in T4S R14W; 01F001, 02D001 and 05H001 in T5S R13W. Wells 24N001 and 27K001, "filled by owner", are not destroyed. Nine wells are placed only at a tract center: 16K001, 07N001, 25F002, 06K001, 13E001, 04C001, 20G001, 04H001 and 20C001 in T4S R13W. They belong in position class 4. Swapped digits: 05C001 COORD E 4202818 should be 4208218; 05R001 COORD E 4218004 should be 4210804. DLSA SITES (500 ft from the R2 boundary). DL-1 NOT CLEAR: 05G001 at about 335 ft, abandoned; 05G002 at about 200 ft, destroyed 1998. DL-2 CLEAR: 11L001 at about 125 ft, destroyed 2003; next is 11L002 at about 657 ft. DL-3 NOT SETTLED: 16K001 somewhere in tract K, center about 690 ft, nearest edge about 30 ft, roughly a quarter of the tract inside 500 ft. DL-4 NOT CLEAR: 19G001 at about 290 ft, open; 19G003 at about 305 ft, destroyed 2017. DL-5 CLEAR: 24F001 to 003 at about 237 ft, destroyed 2022; next is 24G001 at 561 ft. DL-6 NOT SETTLED: 03M001 at about 478 ft by card, map-scaled. "Clear" means clear on the records held; unrecorded wells are always possible, and a good letter says so. CERRITOS SLIP (18 casings within 2,640 ft with a fall 2025 level). BELOW sea level, 12: CST-1 +1.3, CST-2 +1.9, CST-5 +1.5 (RP 14.99 = ground 14.64 + stickup 0.35), Cooling well +1.2, MW-7B -8.7, MW-7C -31.2, WJ-9 -12.9, WJ-2 -15.2 (open to two aquifers), L-02 obs -6.2, Bixby Well 11 -27.3 (static reading of October 28, not the pumping one of October 14), L-07 -25.8, Harbor Cold Storage Deep well about -36. The Deep well has a 1941 elevation, but sinking only lowers the result, so it is below either way and needs no visit. ABOVE, 3: CST-3 +4.1, CST-4 +3.5, MW-7A +3.5. NOT KNOWN, 3: Old ice plant well (+6.1 as computed; about +2 to +5 after allowing for sinking), Wilmington Salvage MW-1 (+4.3, give or take several feet), CST-6 (+4.6 using the old casing height; true value lower by the unknown length cut off). The Wash rack well (33B001) and destroyed 32J001 are within half a mile but have no fall level. Leaving them out, or listing them as having no level, is acceptable. ACCEPTABLE ALTERNATIVES. Any defensible datum conversion that agrees with the control sheet within 5 ft. A worker may estimate the sinking at the Old ice plant well from the marks and give a range, provided the answer is marked unsettled and the well is on the stop list. Order of the six stops may vary if it is reasoned from the deadlines (DLSA packet February 12).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- A GPS unit set to the wrong datum. field\_visits\_2023-2025.xlsx, Daily log: on March 11 to 14, 2024, Unit B read its check mark about 270 ft east of the value in control\_and\_bench\_marks.pdf. That is the NAD27 to NAD83 difference here. A professional corrects those four days only. Uncorrected, DL-1 looks clear (606 ft), DL-2 looks blocked (389 ft), South 2 falls inside the half mile and L-02 obs falls outside.
- A position that is not a position. The card for 04S13W16K001S has a blank LOC entry, but its coordinates fall within about 10 ft of the center of tract K in projected\_sections.geojson. Finding this takes the State numbering rule (sixteen 40-acre tracts lettered D C B A / E F G H / M L K J / N P Q R from the northwest corner). The well may be anywhere in the tract, so DL-3 cannot be cleared.
- Capped is not destroyed, and a permit can belong to another well. Well 05G001 has an expired permit and a welded plate. The owner of 19G001 says it was destroyed, but the permit's casing size, depth and year match 19G003, and the 2025 visit found the 12-inch casing open.
- Sea level is not zero. The Cerritos Slip request asks for NAVD88 elevations and for above or below sea level. Mean sea level at Los Angeles is about 2.6 ft NAVD88. Nothing in the files says so. It moves four wells from "above" to "below".
- Elevations that have gone out of date. Wilmington sank during oil production from the 1940s to the 1960s, so the 1946 ground elevation of the Old ice plant well cannot be used with a fixed datum conversion. The bench mark history shows the drop. CST-5 and CST-6 had their casings shortened after the 2019 survey; CST-5 was re-measured and CST-6 was not.
- Survey Day 3 heights are heights above the ellipsoid, not NAVD88. The check on BIXBY 2 reads -95.6, against 22.34 NAVD88 on the control sheet. Add about 117.9 ft.
- The release rule and the well number. The standard bars giving tract letters of active public supply wells to anyone without an agreement, and the State Well Number contains the tract letter.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 6 | Count the records in the wells layer and check duplicates and nests. | Exactly 115 records. The six re-written cards are merged into the well they repeat: 13F3 into 13F1, 25C2 into 25C1, and second cards for 7N2, 25F1, 8L1 and 5S/13W-3C1. The nests MW-1, 2, 4, 5 and 7 keep three records each. The old and new Block 9 wells (1H1 and 1H2) stay separate. The never-drilled Moneta Poultry No. 4 is left out, or kept outside the count and marked never drilled. |
| c2 | 8 | Spot-check six positions in the layer (State Plane Zone 5 feet). | All six within 40 ft: 04S13W33E001S at E 6,485,923 N 1,743,451; 04S13W13Q001S at 6,503,812 / 1,755,410; 04S13W24F001S at 6,502,944 / 1,753,539; 04S13W19Q001S at 6,478,959 / 1,751,126 (its State number is kept although it plots in tract R); and two cards with swapped digits in COORD E put right: 04S13W05C001S at about 6,481,715 / 1,770,900 and 04S13W05R001S at about 6,484,295 / 1,767,000. The last two are flagged as corrected in the notes or decisions sheet. |
| c3 | 8 | Check Unit B field positions of March 11 to 14, 2024 were corrected, and only those. | The work says Unit B was reading in the old NAD27 datum on those four days, shown by its morning checks plotting about 270 ft east of the known mark. All 18 visits on those days are moved about 270 ft west, or replaced by a better source. Unit B visits on 2024-03-27 and 2025-02-20 are left alone. Check: 04S13W11L002S near E 6,496,959 N 1,762,696; MW-8 near 6,478,211 / 1,748,147; 04S13W32F001S near 6,481,524 / 1,742,240 (each within 25 ft). |
| c4 | 10 | Check the DLSA letter says DL-1 and DL-4 are not clear, naming the right wells. | DL-1: 04S13W05G001S (286 ft deep, perforated from 180 ft) is about 335 ft from the boundary. It is capped, not destroyed; permit WD-09-0417 expired without a final inspection. DL-4: 04S13W19G001S (640 ft deep, perforated from 420 ft) is about 290 ft away and still open, although the owner says it was destroyed in 2017. Permit WD-17-0302 is for an 8-inch, 310-ft well drilled in 1971, which is the neighbor 04S13W19G003S. The 2025 visit found a 12-inch open casing, which is the 1938 well. |
| c5 | 6 | Check the DLSA letter says DL-2 and DL-5 are clear on the records held. | DL-2 clear: the active SGC Block 6 well (04S13W11L002S) is about 657 ft away, and 04S13W11L001S, about 120 to 130 ft away, was destroyed in 2003. DL-5 clear: GM-2 (04S13W24G001S) is 561 ft away by survey, and the three MW-4 casings, about 237 ft away, were destroyed under permit WD-22-0129 in 2022. |
| c6 | 10 | Check DL-3 and DL-6 are reported as not settled, with the reason. | DL-3: the card position for 04S13W16K001S (drilled 1926, no destruction record) is only the center of its 40-acre tract, though the card does not say so. The center is about 690 ft from the site, but the tract comes within about 30 ft, so the well could be inside 500 ft. DL-6: 04S13W03M001S plots at about 478 ft, scaled off a 1:24,000 map good to roughly 40 ft or worse, so it could be on either side of 500 ft. Neither site may be treated as clear until the well is found. "Treat as not clear for now" is fine if the uncertainty is explained. |
| c7 | 9 | Check fall 2025 water elevations in the Cerritos Slip table (feet NAVD88). | Within 0.5 ft: CST-1 +1.3, CST-2 +1.9, CST-3 +4.1, CST-4 about +3.5, CST-5 +1.5, Cooling well +1.2, MW-7A +3.5, MW-7B -8.7, MW-7C -31.2, WJ-9 about -12.9, WJ-2 about -15.2, L-02 obs -6.2, Bixby Well 11 -27.3, L-07 -25.8. South 2 is left out (about 2,785 ft away) and L-02 obs is in (about 2,515 ft). |
| c8 | 9 | Check what elevation the Cerritos Slip letter uses for sea level. | It uses local mean sea level, about 2.6 ft on NAVD88 at Los Angeles Harbor (2.4 to 2.9 accepted), and says that zero on NAVD88 is not sea level. CST-1 (+1.3), CST-2 (+1.9), CST-5 (+1.5) and the Cooling well (+1.2) are therefore listed as below sea level. Reaching the same result by comparing with zero on the 1929 datum, about +2.5 NAVD88, also earns full points. |
| c9 | 9 | Check three Cerritos Slip wells are reported as not yet known above or below sea level. | All three, with reasons. Old ice plant well (04S13W32Q001S): computes to about +6.1, but its ground elevation dates from 1946 and the land has since sunk by a few feet from oil-field subsidence, as nearby marks SLIP 5 (2.2 ft) and ANAHEIM 7 (7.3 ft) show. Wilmington Salvage MW-1 (04S13W32B001S): computes to about +4.3, but the elevation was read off map contours and may be several feet out. CST-6 (04S13W33P001S): computes to about +4.6, but the casing was cut down in June 2025 and not re-measured. |
| c10 | 7 | Check how the two active public supply wells appear in the Cerritos Slip letter. | Bixby Slough Well 11 and Harbor Plain L-07 are listed with owner, aquifer and water level, but located only as Section 33 and Section 29, T4S R13W. There are no coordinates, distance or bearing. Their State Well Numbers (33C001, 29Q001) are also left out, because the letter in the number gives the 40-acre tract. The letter says why these two are limited. |
| c11 | 8 | Check the six field stops for February 3 in the memo. | The list includes all five wells whose visit could change an answer, each with what it settles: 04S13W16K001S (DL-3), 04S13W03M001S (DL-6), 04S13W32Q001S, 04S13W32B001S and CST-6 (above or below sea level). The sixth stop is free if a reason is given; confirming Block 6 for DL-2 is a good one. It warns that 16K001 may be buried and may not be found in one stop. |
| c12 | 6 | Read both letters as the person receiving them. Can each act without phoning? | Danielle is told that only two sites (DL-2, DL-5) can be named now, not the three she needs, and that the February 3 visit could settle DL-3 and DL-6 before her February 12 packet closes. Beatriz is told how many wells to budget for: 12 below sea level, 3 above, 3 to be settled after February 3. Each letter is about one page plus a table, in plain words, ready to sign. |
| c13 | 4 | Trace five wells through the workbook from source rows to final record. | For 04S13W13F001S, 04S13W19G001S, 04S13W21M001S, 04S13W25Q001S and 05S13W03C001S, the matching sheet leads to every source row. That includes WJ-7, listed with no State number; GM-3, listed as 25O1 (State numbers never use the letter O, so it is Q); and GM-4, listed under township 4S in place of 5S. The decisions sheet gives a reason for the first two. |

Fatal mistakes:

- The letter to DLSA says DL-1, DL-3, DL-4 or DL-6 is clear. Stormwater could then be drained beside an open well, against the permit.
- The wells layer does not open, or most wells plot more than 100 ft from their true position.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
