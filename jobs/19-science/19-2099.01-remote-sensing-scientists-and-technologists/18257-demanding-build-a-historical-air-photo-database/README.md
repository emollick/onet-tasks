# Build a historical air photo database

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Scientists and Technologists](../README.md) › demanding assignment for O\*NET task 18257

> **O\*NET task:** Develop or build databases for remote sensing or related geospatial project information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a utility's old aerial film records into a searchable map database, then choose which photos to scan for fourteen closed sites. |
|:---|:---|
| Employer (invented) | Upper Plains Power & Light, Minneapolis, MN |
| To hand over | GeoPackage database, Excel pull list and two-page Word note |
| Time a person needs from scratch | **50 hours** (three estimates: 45, 50, 56) |
| Left for a person after the AI | **20 minutes**, so 99.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kathleen Hicks, Tamarack Basin Environmental  
> **To:** Jeremy Singh, Geospatial & Remote Sensing, Upper Plains Power & Light (jeremy.singh@upperplainspl.com)  
> **Cc:** David Mensah, Alexis Abernathy  
> **Date:** Tuesday, June 9, 2026  
> **Subject:** one database for the old air photos?
>
> Hi Jeremy,
>
> Nice talking last week. David has sent over everything he's got on the basement air photos, and it's all attached. It's a great pile. It just isn't anything I can search yet.
>
> What I'd love is one GeoPackage that opens in QGIS and holds the lot: every exposure flown, every print or negative you still have of it, and every scan. For each exposure I need the date, the real scale, the ground resolved distance, and its outline on the ground as a proper polygon, plus where each of those came from. I'll be adding more sites later, so please build it so I can do that and ask the same questions again.
>
> Now the part I need it for. I have fourteen closed sites and four stretches of time: 1937 to 1944, 1945 to 1954, 1955 to 1964, and 1965 to 1978. Call each site and stretch a box, so 56 boxes. A box is filled when I can look at the whole site in stereo on screen. That means two scans from the same run, the whole site in both, each scan good to 1 m ground resolved distance or better.
>
> For every box, tell me one of three things: it's filled now, it could be filled with more scanning, or it can't be filled. If it can't, tell me why and what the next best thing is.
>
> I have money for 30 new scans, at 2,400 dpi. The scanning house is in Duluth, so whatever you pick gets boxed up and goes by UPS. Please give me a pull list by accession number. The three ash sites (S04, S09 and S12) come first, every box there that can be filled. After that, fill as many of the other boxes as 30 scans will buy.
>
> So, three things back:
>
> 1. the database (.gpkg), with the box answers in it
> 2. the pull list (.xlsx), showing which boxes each scan fills
> 3. a note to me (.docx, two pages at most) with the results, what you had to decide along the way, and what I shouldn't lean on too hard
>
> Friday the 26th would be great. I'm seeing the state reviewer the Monday after and I'd like to have the box table in hand.
>
> Thanks a bunch,  
> Kathleen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [air\_photo\_library\_notes.docx](inputs/air_photo_library_notes.docx) · Word document, 38 KB
- [centers\_batch1\_LP.csv](inputs/centers_batch1_LP.csv) · CSV table, 9 KB
- [centers\_batch2\_KJ.csv](inputs/centers_batch2_KJ.csv) · CSV table, 9 KB
- [centers\_batch3\_LP.csv](inputs/centers_batch3_LP.csv) · CSV table, 9 KB
- [flight\_logs\_typed.xlsx](inputs/flight_logs_typed.xlsx) · Excel workbook, 9 KB
- [inventory\_2025.csv](inputs/inventory_2025.csv) · CSV table, 50 KB
- [lens\_records.pdf](inputs/lens_records.pdf) · PDF, 9 KB
- [plant\_structures.xlsx](inputs/plant_structures.xlsx) · Excel workbook, 7 KB
- [scale\_checks.csv](inputs/scale_checks.csv) · CSV table, 2 KB
- [scan\_manifest.csv](inputs/scan_manifest.csv) · CSV table, 19 KB
- [sites.geojson](inputs/sites.geojson) · map data, 9 KB
- [terrain\_150m.asc](inputs/terrain_150m.asc) · ASC file, 258 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [air\_photo\_index.gpkg](output/air_photo_index.gpkg) · map data, 2.7 MB
- [note\_to\_kathleen.docx](output/note_to_kathleen.docx) · Word document, 39 KB
- [pull\_list.xlsx](output/pull_list.xlsx) · Excel workbook, 20 KB

note\_to\_kathleen.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="note_to_kathleen.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="note_to_kathleen.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kathleen,
>
> I've put together the database, the pull list and the note. The box table is at the top of the note, ready for your meeting with the state reviewer.
>
> **Of your 56 boxes, 8 are filled now, 34 could be filled with more scanning, and 14 can't be filled.** The 30 scans fill 22 of the 34, which brings you to 30. That includes every ash box that can be filled: all four at S04, two at S09 and one at S12. The last 12 boxes would take 24 more scans. The note gives the reason and the next best thing for each of the 14 that can't be filled.
>
> **Before anything goes to UPS:**
> - **The 1940 river negatives should not be shipped.** None has a "SAFETY" edge mark, and many are tacky or sharp-smelling. I've treated them as nitrate film, which is a flammable solid, though nobody has tested them. The pull list sends the paper prints instead. Four boxes, including S09 and S12 for 1937 to 1944, can't be filled because of this.
> - **Someone should check six items on a light table.** In four boxes the site sits close to the edge of a photo. The pull list says what to look for and what to swap in where there is a substitute.
> - **Open the two S08 scans from 1940 first.** Their file names are in the note. If they look soft, hold the six 1940 prints on the list.
>
> **Don't lean too hard on these:**
> - **Ground resolved distance is calculated, not measured.** Nobody has opened the scans. With a stricter way of combining lens and scanner blur, 18 of the 30 boxes would come out just over your limit, at 1.01 to 1.09 m.
> - **The BDG photos are dated August 1955 from what they show.** The year on the log can't be read, and the can and the card index disagree. If they were from 1951, eight of the 56 answers would change.
>
> To add a site, draw it in the `sites` layer, save, and open `box_answers_live`. When the new scans come back, add them to the `scans` table and the answers update. I tested both with the software library QGIS uses to read these files, but not in QGIS itself, so please try it once before you rely on it.
>
> Files are in output/:
> - air_photo_index.gpkg
> - pull_list.xlsx
> - note_to_kathleen.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The answers, 30-scan list and database agree with each other, and the live check reproduces all 56 answers. Unsafe film is kept back and doubts are stated. One slightly wrong range in a caution changes no decision.
- **Nothing** (counts). All three pieces are complete and agree with each other. Record errors were caught, flammable film is kept out of the post, and doubts are stated. The one wrong figure, in a caution, changes no decision.
- **Nothing**. All 56 answers are there, the 30 picks are on the shelf and safe to ship, and no other 30 would fill more boxes. The one wrong figure, in a caution, changes no decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The note and the database's decisions table say simply adding lens and scanner blur would put 18 boxes at 1.01 to 1.09 m. The range should be about 1.05 to 1.09 m. All 18 still miss the 1 m limit, so the warning stands. *(fact or figure)*

The verdict: The box table, pull list and database are right: 8 boxes filled now, and 30 shippable scans bring the total to 30, the most possible, with ash sites first. The only fault found is one slightly wrong range in a caveat, which changes nothing.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It catches the hidden record errors, such as the wrong lens, misdated flight, mislabelled scans and nitrate film, and turns them into reliable answers for all 56 boxes. | It catches the hidden traps in the records, such as hazardous film, wrong lens, misdated flight and false scan tags, and still gives clear box answers. | It catches the traps in the old records, such as the wrong lens, misdated flight, false scan tags and flammable negatives, and still answers all 56 boxes clearly. |
| What holds it back | The note is dense, and one sensitivity range is slightly misstated; the database was never opened in QGIS itself. | The note is dense with flight codes and accession numbers, and the database was never opened in QGIS itself. | The note is dense with mission codes and accession numbers, and the live database views were not tested in QGIS itself. |
| Why this grade | All three items are complete and usable. The database recalculates answers for new sites, the scan list keeps hazardous film out of UPS, and the note is candid about limits. Most professionals would miss some of the buried record errors. | All three items are complete and usable. The 56 answers and 30-scan list hold up, unsafe film is kept out of the mail, and the limits are stated honestly. The one known slip, a slightly wrong range, changes nothing. | All three items are complete and usable. The box answers hold up, the hazardous film stays out of the UPS box, and doubtful photos are flagged with substitutes. The one confirmed slip changes nothing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The box answers, pull list and database do what was asked, and the main risks are stated plainly. The two unmentioned decisions are recorded in the database, and the loose tank farm wording matters only if one check fails.
- **Nothing** (the middle answer). All 56 answers, the 30-scan list and a working database are there and agree. The main risks are clearly flagged. The two decisions missing from the note are in the database and would not change what gets shipped.
- **Nothing**. All 56 answers are there, the 30 items are on the shelf and can be shipped, and the main risks are stated plainly. The two omissions and one loose instruction would not change what gets sent or reported.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Add two short points to the note's decisions section: the frame-skipping 1940 pair, its thin overlap and the box depending on it, and why the 1940 flying height was reread.
- **20 minutes** (counts). Add two short points to the note's decisions section: the frame-skipping 1940 pair, its 19% overlap and the box it saves; and 1940 height read as above ground, with reasons.
- **25 minutes**. Add two short points to the note's decisions section: the frame-skipping 1940 pair, its thin overlap and the box it buys, and why the 1940 height was read as above ground.

### Confirmed mistakes

Mistakes that matter:

1. The note leaves out two decisions the client asked to hear about: pairing two 1940 photos that skip a frame and overlap only about 19%, without which 30 scans reach 29 boxes, and reinterpreting the 1940 flying height. Both are recorded only in the database. *(missing)*

Slips that would do no harm:

1. If the tank farm (S10) is cut off in the 1971 photo, the pull list says to "spend the scan elsewhere". No single scan can fill another box, so it should say the scan buys only a next-best view. *(reasoning or advice)*

The verdict: The box answers, the 30-scan list and the searchable database are all correct, and the list fills the most boxes 30 scans can. The note omits two decisions behind the 1940 photos, and one fallback instruction on the pull list is unhelpful.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It catches the buried record errors and keeps possible nitrate film out of UPS, so the 56 answers and 30-scan list can be trusted. | It resolves conflicting records on dates, lenses, datums and scan resolution, then turns them into a clear box table and a safe, usable pull list. | It catches the buried traps in the records, such as wrong lens, misdated mission, false scan tags and nitrate film, and turns them into usable box answers. |
| What holds it back | The note omits two decisions she asked to hear about: the thin-overlap 1940 pair and the reinterpreted 1940 flying height. | The note omits two decisions she asked to hear about: the skipped-frame 1940 pair with thin overlap, and the reinterpreted 1940 flying height. | The note omits two decisions the client asked to hear about: the thin-overlap 1940 pair and the reinterpreted 1940 flying height. |
| Why this grade | All three items are usable as delivered. It corrects wrong dates, lenses, map datums and scan resolutions that many professionals would miss, and the database updates itself. The two decisions left out of the note are recorded in the database. | All three items arrived and work. It caught hidden record errors and kept possibly flammable film out of UPS. Two undisclosed choices belong in the note, but they are logged in the database and affect little. | All three items arrived and work: a database that recalculates answers, a careful pull list and a clear two-page note. Most professionals would miss at least one record error caught here. The two unreported decisions are logged in the database. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 911 exposures independently (datum shifts, five digit slips, CSL lens, SAE altitude above ground, REG missing frame 34). My scales, outlines and edge margins matched the database; where TLC strip 1 differed at first, the error was mine.
- Worked out the 56 boxes from scratch: 8 filled, 34 fillable, 14 not fillable, with the same boxes in each group.
- Ran an optimiser with the fillable ash boxes forced in: 30 scans can reach at most 30 filled boxes, and the pull list reaches 30. The remaining 12 boxes need 24 more scans, as stated.
- Checked all 30 accession numbers against the inventory: form, shelf box, condition, status and existing scans are correct. No SAE negatives, signed-out or damaged items are on the list.
- Checked the next-best accession numbers and the coverage figures (90%, 78%, 76%, a third, two halves): all hold.
- Checked the sensitivity claims by hand: 18 of 30 boxes go over 1 m if the blurs are simply added, and 8 answers change if BDG is 1951. Both hold.
- Checked the BDG 1955 dating, the CSL lens swap, duplicate scan checksums, true scan dpi and the nitrate reasoning against inputs/: all supported.
- GeoPackage: integrity check passes. Adding the 30 scans turns box\_answers\_live to 30 filled, and adding a test site returns four answers. Tested with SQLite, not QGIS.
- Tested the pull list swaps: UP-3119 for UP-3121 keeps 30 boxes, and the CIR swap keeps S09 and loses only S01 1955 to 1964, as stated. The S10 advice to spend the freed scan elsewhere does not work.
- Looked at both note pages and two of the seven pull list page images: the note is two pages and readable.

Inspector 2:

- Rebuilt the whole index from inputs/ in my own code (datum shift, digit slips, altitude type, lens swap, terrain, outlines). All 56 box answers match the submission: 8 filled, 34 could be filled, 14 can't.
- Compared all 911 exposure outlines, scales and ground resolved distances with mine. Scale and film ground resolved distance agree within about 0.2%. Centers agree within 2 m where read and within 36 m where interpolated.
- Checked all 1,110 items against the inventory: exposure link, condition, status, shelf box and can-ship flag. No differences.
- Checked all 215 scans for real dpi, duplicate checksums and rejected frames. The manifest itself ties BDG\_1\_054 and CIR\_1\_037 to the neighbouring accessions, as the note says.
- Solved for the best use of 30 scans with the ash boxes forced in. The maximum is 22 new boxes (30 filled in total), and filling every possible box takes 54 scans. Both match the submission (30 + 24).
- Checked every pull list row against the inventory: accession, shelf box, label, form, condition, shippability, existing scan dpi and pairing. All correct, and no nitrate-suspect negatives are listed.
- Checked the swap advice on the pull list for S03, S04, S09 and S10. The substitutes exist, can be shipped and work as described.
- Checked the next best thing for the 14 boxes that can't be filled: accession numbers, forms, existing scans and coverage (90%, 77 to 78%, 76 to 77%, one third, S06 in two halves). All hold.
- Re-ran with BDG dated 1951: exactly 8 answers change, as stated.
- Added lens and scanner blur directly instead of by root sum of squares: 18 of 30 boxes exceed 1 m, at 1.05 to 1.09 m by my figures, consistent with the note.
- Checked the BDG dating, CSL lens swap and SAE altitude reading against the ledgers, lens cards and ruler checks. All are supported.
- Added 40 random new sites to a copy of the GeoPackage. box\_answers\_live matched my own calculation on all 160 new boxes.
- Added the 30 new scans to the copy. The live view gave 30 filled, 12 could be filled and 14 can't, matching the after\_30\_scans column. The database integrity check passed. Not opened in QGIS itself.
- Viewed both note pages and three of the seven pull list pages, and compared the note's box table with the database and workbook. The note is two pages, legible and consistent.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWER IS BUILT<br>1. Centres. Batch 1 is NAD27 state plane south (feet). Batch 2 is UTM zone 15 on NAD27, because 1967 USGS quads carry NAD27 ticks; NAD83 northing is about 215 m more and easting about 16 m less. The check corners CP1 to CP3 confirm this: batches 1 and 3 agree, batch 2 is off by about 215 m. Batch 3 is NAD83. REG has only strip ends, so centres are spaced evenly between them, allowing for the skipped number 34 (REG 1-36 near 468696 E, 4965356 N).<br>2. Scale = (height above sea level minus terrain) / calibrated focal length. SAE height is already above ground. Typical results, with film ground resolved distance (scale / line pairs per mm): BIQ 1:20,000, 1.11 m; SAE 1:15,820, 0.72 m; TLC 1:9,700, 0.39 m; BDG 1:12,000, 0.43 m; CSL 1:12,000, 0.55 m with lens K-8814; UPW 1:20,100, 0.53 m; RVR 1:6,250, 0.16 m; REG 1:23,900, 0.57 m; CIR 1:12,000, 0.29 m. Allow 3 percent.<br>3. Footprint = image size x scale, turned to the flight line. BIQ is 7 in. along the flight and 9 in. across.<br>4. Scan distance = worse of film distance and two pixels on the ground. Using 2.0 to 2.8 pixels, or combining the two as a root sum of squares, changes no box. BIQ fails on film alone, so no BIQ scan can ever meet 1 m.<br>5. A frame can be pulled if an item is IN, condition is not 3, and it is not an SAE negative. UPW even-numbered negatives no longer exist. CSL roll 1 negatives are on loan, so prints are used. RVR roll 1 exposures 35 to 68 were rejected for cloud and do not count.
   - The work **agrees**
2. BOX TABLE WITH EVERY VALID PAIR. Accession numbers in brackets are the best item to pull. "Good scan exists" means no pull is needed.<br>S01 1937-44: CANNOT<br>S01 1945-54: CANNOT<br>S01 1955-64: MORE SCANNING: BDG 1-2 (UP-2570) + BDG 1-3 (UP-2571)<br>S01 1965-78: MORE SCANNING: REG 1-2 (UP-3087) + REG 1-3 (UP-3088) OR CIR 1-1 (UP-3149) + CIR 1-2 (UP-3150)<br>S02 1937-44: MORE SCANNING: SAE 1-45 (UP-2271) + SAE 1-46 (UP-2273)<br>S02 1945-54: MORE SCANNING: TLC 2-6 (UP-2541) + TLC 2-7 (UP-2542)<br>S02 1955-64: MORE SCANNING: BDG 1-53 (good scan exists) + BDG 1-54 (UP-2655) OR UPW 1-31 (UP-2915) + UPW 1-33 (good scan exists)<br>S02 1965-78: MORE SCANNING: REG 1-26 (UP-3111) + REG 1-27 (UP-3112) OR CIR 1-47 (UP-3199) + CIR 1-48 (UP-3200)<br>S03 1937-44: MORE SCANNING: SAE 2-11 (UP-2320) + SAE 2-12 (UP-2322) OR SAE 2-11 (UP-2320) + SAE 2-13 (UP-2324) OR SAE 2-12 (UP-2322) + SAE 2-13 (UP-2324)<br>S03 1945-54: MORE SCANNING: TLC 2-16 (UP-2551) + TLC 2-17 (UP-2552) OR TLC 2-16 (UP-2551) + TLC 2-18 (UP-2553) OR TLC 2-17 (UP-2552) + TLC 2-18 (UP-2553)<br>S03 1955-64: MORE SCANNING: BDG 2-36 (UP-2715) + BDG 2-37 (good scan exists) OR BDG 2-14 (UP-2693) + BDG 2-15 (UP-2694) OR CSL 2-214 (UP-2866) + CSL 2-215 (UP-2867) OR UPW 1-41 (UP-2922) + UPW 1-43 (UP-2924)<br>S03 1965-78: MORE SCANNING: REG 1-35 (UP-3119) + REG 1-36 (UP-3120) OR REG 1-35 (UP-3119) + REG 1-37 (UP-3121) OR REG 1-36 (UP-3120) + REG 1-37 (UP-3121) OR CIR 2-38 (UP-3238) + CIR 2-39 (UP-3239) OR CIR 2-38 (UP-3238) + CIR 2-40 (UP-3240) OR CIR 2-39 (UP-3239) + CIR 2-40 (UP-3240)<br>S04 1937-44: MORE SCANNING: SAE 2-10 (UP-2318) + SAE 2-11 (UP-2320) OR SAE 2-32 (UP-2361) + SAE 2-33 (UP-2363)<br>S04 1945-54: MORE SCANNING: TLC 2-20 (UP-2555) + TLC 2-21 (UP-2556)<br>S04 1955-64: FILLED NOW: BDG 2-38 (good scan exists) + BDG 2-39 (good scan exists) OR CSL 2-212 (UP-2864) + CSL 2-213 (UP-2865) OR CSL 2-226 (UP-2879) + CSL 2-227 (UP-2880)<br>S04 1965-78: MORE SCANNING: REG 1-36 (UP-3120) + REG 1-37 (UP-3121) OR REG 1-36 (UP-3120) + REG 1-38 (UP-3122) OR REG 1-37 (UP-3121) + REG 1-38 (UP-3122)<br>S05 1937-44: CANNOT<br>S05 1945-54: CANNOT<br>S05 1955-64: FILLED NOW: CSL 1-130 (good scan exists) + CSL 1-131 (good scan exists) OR BDG 1-64 (UP-2666) + BDG 1-65 (UP-2669)<br>S05 1965-78: MORE SCANNING: REG 1-20 (UP-3105) + REG 1-21 (UP-3106) OR CIR 1-35 (UP-3183) + CIR 1-36 (UP-3184)<br>S06 1937-44: MORE SCANNING: SAE 2-8 (UP-2314) + SAE 2-9 (UP-2316) OR SAE 2-34 (UP-2365) + SAE 2-35 (UP-2367)<br>S06 1945-54: CANNOT<br>S06 1955-64: FILLED NOW: BDG 2-41 (good scan exists) + BDG 2-42 (good scan exists) OR CSL 2-209 (UP-2861) + CSL 2-210 (UP-2862) OR CSL 2-229 (UP-2882) + CSL 2-230 (UP-2883)<br>S06 1965-78: MORE SCANNING: REG 1-38 (UP-3122) + REG 1-39 (UP-3123) OR CIR 2-34 (UP-3234) + CIR 2-35 (UP-3235)<br>S07 1937-44: MORE SCANNING: SAE 1-55 (UP-2288) + SAE 1-56 (UP-2290) OR SAE 1-55 (UP-2288) + SAE 1-57 (UP-2292) OR SAE 1-56 (UP-2290) + SAE 1-57 (UP-2292)<br>S07 1945-54: MORE SCANNING: TLC 1-22 (UP-2473) + TLC 1-23 (UP-2475)<br>S07 1955-64: FILLED NOW: CSL 1-128 (good scan exists) + CSL 1-129 (good scan exists) OR BDG 1-66 (UP-2670) + BDG 1-67 (UP-2671) OR CSL 1-148 (UP-2834) + CSL 1-149 (UP-2836) OR UPW 1-23 (UP-2909) + UPW 1-25 (UP-2910)<br>S07 1965-78: FILLED NOW: RVR 1-22 (good scan exists) + RVR 1-23 (good scan exists) OR REG 1-19 (UP-3104) + REG 1-20 (UP-3105) OR CIR 1-33 (UP-3181) + CIR 1-34 (UP-3182)<br>S08 1937-44: FILLED NOW: SAE 2-36 (good scan exists) + SAE 2-37 (good scan exists)<br>S08 1945-54: MORE SCANNING: TLC 2-26 (UP-2561) + TLC 2-27 (UP-2562)<br>S08 1955-64: MORE SCANNING: CSL 2-232 (UP-2885) + CSL 2-233 (UP-2886)<br>S08 1965-78: MORE SCANNING: REG 1-39 (UP-3123) + REG 1-40 (UP-3124) OR REG 1-47 (UP-3131) + REG 1-48 (UP-3132)<br>S09 1937-44: CANNOT<br>S09 1945-54: CANNOT<br>S09 1955-64: MORE SCANNING: BDG 2-6 (UP-2685) + BDG 2-7 (UP-2686) OR CSL 1-151 (UP-2840) + CSL 1-152 (UP-2842)<br>S09 1965-78: MORE SCANNING: RVR 2-41 (UP-3022) + RVR 2-42 (UP-3023) OR REG 1-18 (UP-3103) + REG 1-19 (UP-3104) OR REG 1-39 (UP-3123) + REG 1-40 (UP-3124) OR CIR 2-17 (UP-3217) + CIR 2-18 (UP-3218)<br>S10 1937-44: MORE SCANNING: SAE 2-38 (UP-2373) + SAE 2-39 (good scan exists)<br>S10 1945-54: FILLED NOW: TLC 1-37 (good scan exists) + TLC 1-38 (good scan exists)<br>S10 1955-64: MORE SCANNING: CSL 2-234 (UP-2887) + CSL 2-235 (UP-2888)<br>S10 1965-78: MORE SCANNING: REG 1-46 (UP-3130) + REG 1-47 (UP-3131)<br>S11 1937-44: MORE SCANNING: SAE 2-39 (good scan exists) + SAE 2-40 (UP-2377) OR SAE 2-39 (good scan exists) + SAE 2-41 (UP-2379) OR SAE 2-40 (UP-2377) + SAE 2-41 (UP-2379)<br>S11 1945-54: FILLED NOW: TLC 1-35 (good scan exists) + TLC 1-36 (good scan exists)<br>S11 1955-64: MORE SCANNING: BDG 2-48 (UP-2727) + BDG 2-49 (UP-2728) OR CSL 2-236 (UP-2889) + CSL 2-237 (UP-2890) OR UPW 1-53 (UP-2931) + UPW 1-55 (UP-2933)<br>S11 1965-78: MORE SCANNING: REG 1-45 (UP-3129) + REG 1-46 (UP-3130)<br>S12 1937-44: CANNOT<br>S12 1945-54: CANNOT<br>S12 1955-64: CANNOT<br>S12 1965-78: MORE SCANNING: REG 1-15 (UP-3100) + REG 1-16 (UP-3101)<br>S13 1937-44: MORE SCANNING: SAE 2-41 (UP-2379) + SAE 2-42 (UP-2381)<br>S13 1945-54: CANNOT<br>S13 1955-64: CANNOT<br>S13 1965-78: MORE SCANNING: REG 1-42 (UP-3126) + REG 1-43 (UP-3127) OR REG 1-44 (UP-3128) + REG 1-45 (UP-3129)<br>S14 1937-44: MORE SCANNING: SAE 2-1 (UP-2300) + SAE 2-2 (UP-2302)<br>S14 1945-54: CANNOT<br>S14 1955-64: CANNOT<br>S14 1965-78: MORE SCANNING: REG 1-42 (UP-3126) + REG 1-43 (UP-3127) OR CIR 2-25 (UP-3225) + CIR 2-26 (UP-3226)
   - The work **agrees**
3. PULL LIST<br>The most that 30 scans can do is 30 filled boxes, 8 now and 22 new (proved by integer programming). The ash sites need 12 scans if done alone. One best set: UP-2655 (BDG 1-54), UP-2685 (BDG 2-6), UP-2686 (BDG 2-7), UP-2715 (BDG 2-36), UP-3149 (CIR 1-1), UP-3150 (CIR 1-2), UP-3183 (CIR 1-35), UP-3184 (CIR 1-36), UP-3199 (CIR 1-47), UP-3200 (CIR 1-48), UP-3100 (REG 1-15), UP-3101 (REG 1-16), UP-3119 (REG 1-35), UP-3120 (REG 1-36), UP-3122 (REG 1-38), UP-3123 (REG 1-39), UP-3124 (REG 1-40), UP-3126 (REG 1-42), UP-3127 (REG 1-43), UP-3129 (REG 1-45), UP-3130 (REG 1-46), UP-3131 (REG 1-47), UP-2318 (SAE 2-10), UP-2320 (SAE 2-11), UP-2324 (SAE 2-13), UP-2373 (SAE 2-38), UP-2379 (SAE 2-41), UP-2381 (SAE 2-42), UP-2555 (TLC 2-20), UP-2556 (TLC 2-21). Other sets that also reach 30 are equally right. To check a list, mark its accession numbers in the pair table and count the boxes with a complete pair. Choosing the cheapest box each time without planning for frames that serve two or three sites reaches about 26. Key sharing: SAE 2-11, SAE 2-41 and the REG run from 1-36 to 1-47. Another form of the same exposure is acceptable if it can be scanned, though an original negative is better than a print where it is safe to ship.<br>With the set above, these fillable boxes are left for later: S01 1955-64, S02 1937-44, S02 1945-54, S03 1945-54, S06 1937-44, S07 1937-44, S07 1945-54, S08 1945-54, S08 1955-64, S10 1955-64, S11 1955-64, S14 1937-44. Scanning for all 42 fillable boxes would take 54 scans, 24 more than the budget. A good note says this.
   - The work **agrees**
4. BOXES THAT CANNOT BE FILLED<br>1937-44 at S01, S05, S09, S12: the only frames good enough are SAE, and at least one of each pair exists only as a presumed-nitrate negative. Next best is a BIQ stereo pair at about 1.11 m: S01 BIQ 3-20/21 (UP-2119, UP-2120, not scanned); S05 BIQ 4-7/8 (scanned); S09 BIQ 4-28/29 (scanned); S12 BIQ 4-50/51 (UP-2204, UP-2205, not scanned). Copying the SAE negatives in house or through a hazardous materials carrier is also a good answer.<br>1945-54 at S01: TLC 1-63 cannot be scanned and has no print. Next best is the single print TLC 1-62 (UP-2531). At S06: only one frame covers it, TLC 2-23 (UP-2558). At S05, S09, S12, S13, S14: no TLC frame covers the whole site. Next best is the nearest other year, such as SAE 1940 or BDG 1955, or a partial view.<br>1955-64 at S12, S13, S14: the only stereo pairs are UPW and one negative of each was discarded (UPW 1-18, 1-52, 1-50). Single frames covering the site: S12 BDG 1-75 (UP-2679), CSL 1-157 (print UP-2852), UPW 1-19 (UP-2906); S13 CSL 2-238 (UP-2891), UPW 1-53 (UP-2931); S14 BDG 2-1 (UP-2680), BDG 2-50 (UP-2729), CSL 2-201 (UP-2853), UPW 1-51 (UP-2930).
   - The work **agrees**
5. TELL-TALE WRONG RESULTS<br>One pixel taken as resolved distance: 25 boxes filled now. BDG left at 1951: S01, S05, S06 and S09 wrongly open up in 1945-54. CSL left on the 6 in. lens: S12, S13 and S14 wrongly fillable in 1955-64. NAD27 missed: S02, S03, S04 and S10 wrongly lost and S05 and S09 wrongly gained in 1945-54, and S01 lost in 1955-64. North-up TLC squares: S02, S03, S04, S07 and S08 wrongly lost in 1945-54. SAE negatives shipped: S01, S05, S09 and S12 wrongly fillable in 1937-44. BIQ passed as better than 1 m gives the same four boxes.
   - The work **agrees**
6. LIMITS A GOOD NOTE STATES<br>Centres are read to 20 or 30 m, the photos are treated as vertical, and terrain is coarse, so outlines are good to very roughly 50 to 100 m. Contact prints resolve less than the negative figures suggest. The BDG year is inferred. Scan quality comes from the manifest and nobody has opened the files.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Batch 2 centres were read off 1967 quads whose UTM ticks are NAD27, and no file says so (air\_photo\_library\_notes.docx, centers\_batch2\_KJ.csv). A professional knows this, or sees the 215 m gap at CP1 to CP3, and converts to NAD83.
- SAE altitude is above ground while every other mission logs height above sea level (flight\_logs\_typed.xlsx). It shows only when scale is worked out and compared with scale\_checks.csv.
- CSL log sheet names the wrong lens. lens\_records.pdf shows that lens was out for repair and another was in the aircraft. Scale checks agree, but four were made on 2x enlargements and must be halved using inventory\_2025.csv.
- BDG has a 1951 can label, a 1957? card and an unreadable log year. Lens record, photo notes and plant\_structures.xlsx together allow only August 1955, which moves the mission to another stretch of time.
- Scan quality needs expert knowledge: two pixels or more per line pair, limited again by the film. The dpi tags are unreliable (CIR tagged 2400 is really 400; RVR tagged 72 is really 1200).
- SAE negatives from 1940 have no SAFETY edge marking, so they must be presumed nitrate and cannot go by UPS. Prints exist for only some frames, which closes four boxes.
- Thirty scans cannot fill all 34 open boxes. Frames shared between neighbouring sites must be planned together after the ash sites are secured.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Compare the delivered 56-box table with the key grid, box by box. | At least 55 of 56 boxes agree. Key totals: 8 filled now, 34 fillable with more scanning, 14 cannot be filled. Grid in order 1937-44/1945-54/1955-64/1965-78, N = filled now, M = more scanning, X = cannot: S01 X/X/M/M; S02 M/M/M/M; S03 M/M/M/M; S04 M/M/N/M; S05 X/X/N/M; S06 M/X/N/M; S07 M/M/N/N; S08 N/M/M/M; S09 X/X/M/M; S10 M/N/M/M; S11 M/N/M/M; S12 X/X/X/M; S13 M/X/X/M; S14 M/X/X/M. An X box shown as fillable only by special handling of SAE negatives counts as agreeing. |
| c2 | 9 | Open exposure BDG 2-38 or TLC 1-1 in the database and check its centre. | Batch 2 coordinates (TLC, BDG, CSL) were treated as NAD27 and shifted to NAD83. BDG 2-38 sits near UTM 470156 E, 4965984 N (lat 44.8466, lon -93.3777); TLC 1-1 near 456192 E, 4956895 N (44.7641, -93.5536). Allow 40 m. |
| c3 | 7 | Check the scale stored for the SAE (1940) exposures. | About 1:15,820 (accept 1:15,500 to 1:16,100), because the logged 10,890 ft is height above ground for this mission only, as the five SAE scale checks show. All other missions use height above sea level minus terrain. |
| c4 | 7 | Check the lens and ground resolved distance recorded for the CSL (1957) exposures. | Lens corrected from MF-1142 to K-8814 (8 1/4 in., 209.81 mm, 22 lp/mm), scale about 1:12,000 and ground resolved distance about 0.55 m. Reason: MF-1142 was out for repair 29 Apr to 22 Jul 1957, and scale checks give 1:12,000 once the 18x18 enlargements are halved. |
| c5 | 8 | Check the date given to the BDG mission and the reason for it. | 17 and 18 August 1955, so it falls in the 1955-64 stretch, with evidence from at least two sources: lens T-2960 was new in March 1953; No. 3 stack at Grand Marsh half built (April to December 1955); trestle gone (October 1954); Pond 2 dike part built (June to October 1955). Shown as inferred, not read off the log. |
| c6 | 10 | Check how ground resolved distance was worked out for existing scans, and how many pass 1 m. | Each scan uses the worse of film limit (scale divided by line pairs per mm) and at least two scan pixels, with pixel size from image pixels over film size and not the dpi tag. About 69 of 215 files pass: BDG 14, CSL roll 1 19, RVR 22, TLC roll 1 2,400 dpi 6, UPW enlargements 5, SAE 2,400 dpi 3. Counting duplicates once (68) or leaving out 9 cloudy RVR scans is fine. |
| c7 | 8 | Check whether any SAE original negative is on the pull list, and whether the note says why not. | No SAE item of form ON is listed. Note says 1940 film with no SAFETY edge marking must be presumed cellulose nitrate, a flammable hazardous material that cannot go in an ordinary UPS box. SAE contact prints are listed in its place. |
| c8 | 11 | Using the pair table in the answers, count the boxes the pull list really fills. | 30 or fewer items, all on the shelf and scannable, filling 22 more boxes for 30 in total. These include all six open ash-site boxes: S04 1937-44, 1945-54, 1965-78; S09 1955-64, 1965-78; S12 1965-78. Any set that does this is right. |
| c9 | 6 | View the TLC and BIQ footprints on a map, or read their corner coordinates. | TLC outlines are squares of about 2.2 km turned to the flight line (about 71 degrees from north). BIQ outlines are rectangles of about 3.55 km north-south by 4.56 km east-west. |
| c10 | 4 | Check what is said about scans BDG\_1\_054\_ON.tif and CIR\_1\_037\_ON.tif. | Both are found to be copies of the file before them (same md5 and accession: BDG 1-53 and CIR 1-36). BDG 1-54 is treated as not scanned, so S02 1955-64 is not filled now and needs UP-2655 or another valid scan. |
| c11 | 5 | Count rows for exposures, physical items and scan files, and check how they link. | Separate linked tables: 911 exposures, 1,110 items, 215 scan files. The 16 CSX prints link to existing BIQ exposures and add no new ones. RVR strip 2 (26 April, cloud, rejected) and its refly (3 May 1966) are separate exposures. |
| c12 | 4 | Check the centres of TLC 2-20, BDG 1-53, TLC 1-9, SAE 2-29 and BIQ 4-17. | At least four of the five mistyped centres are found and corrected to sit on their flight line. Right positions in UTM NAD83: TLC 2-20 471128, 4965329; BDG 1-53 459199, 4962128; TLC 1-9 462832, 4959208; SAE 2-29 465413, 4967195; BIQ 4-17 474723, 4963711. Allow 100 m. |
| c13 | 4 | Check the reason and next best option given for the boxes that cannot be filled. | Each of the 14 has a specific reason and a specific fallback. The 1937-44 boxes at S01, S05, S09 and S12 point to BIQ stereo pairs at about 1.1 m, just short of 1 m. The 1955-64 boxes at S12, S13 and S14 point to single frames or overlap between runs. Details are in the answers. |
| c14 | 5 | Pick one exposure and trace its values; then see how a new site would be answered. | Values as logged sit beside the values adopted, with source or reason, for date, lens, altitude and centre. Polygons open in QGIS in a declared coordinate system. A saved query, view, model or script with clear steps reproduces the box answers when a site is added. |

Fatal mistakes:

- The GeoPackage is missing, will not open, or has no exposure polygons.
- Exposure outlines are grossly misplaced, for example kilometres from the sites because state plane feet were read in the wrong system.
- The pull list has no usable accession numbers, or most of the items on it are missing, on loan or unscannable.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
