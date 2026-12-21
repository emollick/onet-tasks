# Update the curb database and loading map

[All jobs](../../../README.md) › [Science](../../README.md) › [Urban and Regional Planners](../README.md) › demanding assignment for O\*NET task 22227

> **O\*NET task:** Prepare, develop and maintain maps and databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Bring a district's 2023 curb regulation database up to 2026 and produce a two-time truck loading map, a web map layer and a one-page note. |
|:---|:---|
| Employer (invented) | Newtown Basin Local Development Corporation, Queens, New York, NY |
| To hand over | Excel database, 24x36 PDF map, GeoJSON file and one-page Word note |
| Time a person needs from scratch | **34 hours** (three estimates: 30, 34, 34) |
| Left for a person after the AI | **5 minutes**, so 99.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 5 minutes, 5 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#curb-map** · Newtown Basin Local Development Corporation · Thursday, November 12, 2026
>
> **Kevin Gilbert** 9:14 AM  
> morning! ok so Alexis got the meeting with the DOT borough office, Tues the 24th. trucks and the curb. can you bring the curb database up to 2026 and make her a map out of it? everything's in the folder: the 2023 database, the walk Selam and Ben did last month, the sign file from DOT, an email from Tamika, the GIS layers
>
> **Kevin Gilbert** 9:17 AM  
> the map is one 24x36 sheet, PDF, with the district on it twice: 8:30 on a Tuesday morning and 1:30 the same Tuesday (normal school week). three kinds of curb:
> - truck-only (truck loading, commercial meters)
> - a truck can legally load there but it's fighting cars for the spot
> - a truck can't load there
>
> **Alexis Kelly** 9:21 AM  
> Please put the hours and the length right on the truck-only stretches so I'm not squinting at a table. It goes on the wall, and half the room will get it as an 11x17 black and white copy.
>
> **Noah Watkins** 9:26 AM  
> can I get the same thing as one geojson? I just drop it into the web map, no GIS on my end. one feature per piece of curb, with what it is at both times
>
> **Kevin Gilbert** 9:31 AM  
> and a note to Alexis, one page, Word:
> - feet of each kind at each time
> - how many trucks fit in the truck-only curb at each time. figure 35 ft a truck, one behind the other
> - where DOT's file and the street don't agree
> - anything else she should know before she stands up next to this map
>
> **Kevin Gilbert** 9:33 AM  
> go with what's actually posted out there, not what DOT thinks is out there
>
> **Kevin Gilbert** 9:34 AM  
> so that's 4 things: the database (xlsx, same tabs as 2023, Changes tab filled in for this round), the map, the geojson, the note. next Wednesday is fine
>
> **Alexis Kelly** 9:40 AM  
> Thank you!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RE\_ Pickett St signs.eml](inputs/RE_%20Pickett%20St%20signs.eml) · email, 1 KB
- [blocks\_and\_water.geojson](inputs/blocks_and_water.geojson) · map data, 6 KB
- [buildings.geojson](inputs/buildings.geojson) · map data, 54 KB
- [curb\_faces.geojson](inputs/curb_faces.geojson) · map data, 8 KB
- [curb\_walk\_oct2026.xlsx](inputs/curb_walk_oct2026.xlsx) · Excel workbook, 27 KB
- [curbdb\_2023.xlsx](inputs/curbdb_2023.xlsx) · Excel workbook, 22 KB
- [dot\_sign\_extract\_2026-09-08.csv](inputs/dot_sign_extract_2026-09-08.csv) · CSV table, 44 KB
- [street\_centerlines.geojson](inputs/street_centerlines.geojson) · map data, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [curb\_map\_2026.geojson](output/curb_map_2026.geojson) · map data, 241 KB
- [curb\_map\_2026.pdf](output/curb_map_2026.pdf) · PDF, 169 KB
- [curbdb\_2026.xlsx](output/curbdb_2026.xlsx) · Excel workbook, 26 KB
- [note\_to\_alexis.docx](output/note_to_alexis.docx) · Word document, 38 KB

curb\_map\_2026.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="curb_map_2026.pdf, page 1" width="420"></a>

note\_to\_alexis.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="note_to_alexis.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Kevin, the 2026 database, the map, the geojson and the one-page note to Alexis are done.
>
> | Tuesday | 8:30 am | 1:30 pm |
> |---|---|---|
> | Truck-only | 2,205 ft | 2,355 ft |
> | Truck can load, competing with cars | 10,138 ft | 12,126 ft |
> | Truck can't load | 7,805 ft | 5,667 ft |
> | Trucks that fit in truck-only | 50 | 53 |
>
> **What Alexis should know first**
> - **Harbeck, north side:** it has no truck space at 8:30. DOT's 7–10am No Standing rule (May 2025) overrides the truck signs there.
> - **Galley, south side, Ropewalk to Pickett:** DOT's file has 162 ft of truck loading there, but the signs are gone.
> - **Orsman, Harbeck to Tannery:** the truck zone is posted 40 ft short of DOT's order. Putting the signs back here and on Galley adds 5 trucks at both hours.
> - **Con Ed on Tannery:** I counted that truck zone by its permanent signs, as the database rules say. It is closed through January 29. Without it the counts are 46 and 49.
>
> **The 2023 database had mistakes, now fixed**
> - The two sides of Tannery between Ropewalk and Pickett were swapped.
> - A truck zone on Tannery was missing.
> - One Galley truck zone had the wrong hours.
>
> **Calls I made, please check**
> - I took out 15 ft each side of every hydrant. That is the city rule; our database only stores the hydrant's location.
> - No Parking and street-cleaning curb counts as curb where a truck can load.
> - The Lyle hydrant was at 188 ft in 2023 and the walk put it at 109. I treated 188 as our error. It sits inside a truck zone, so have Ben confirm it.
> - The Orsman sign is logged as a street change, meaning it moved since 2023.
> - Selam couldn't reach the last 110 ft of Galley's south side before Sturgis, so that part is carried over from 2023.
>
> The Changes tab has 41 new rows, C26-01 to C26-41, below the 2023 ones.
>
> **For Noah:** the geojson is in standard web map coordinates, with 453 pieces. Color by `kind_0830` and `kind_1330`; the values are `truck_only`, `shared` and `no_loading`.
>
> Print the map at 100% for the wall. I checked it in gray at 11x17: the three kinds stay distinct and the labels are readable.
>
> Files are in output/:
> - curbdb_2026.xlsx
> - curb_map_2026.pdf
> - curb_map_2026.geojson
> - note_to_alexis.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The map, database, web file and note agree and follow the posted signs. The note loosely places one truck zone "near Lyle", but it names the right street, and the map marks the only zone ending at noon.
- **Nothing** (the middle answer). The totals and truck counts recompute exactly, the map reads well in gray, and the sign conflicts are handled properly. The note's loose "near Lyle" wording is harmless because the map labels that zone "6am–noon".
- **Nothing**. Footage and truck counts matched when recalculated from the database, and the map reads clearly in gray. The note describes one truck zone's position loosely, but the map beside Alexis shows it correctly with its noon ending.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. In both bullets of the note, replace "near Lyle" with "north side, just east of Sturgis" for the Galley zone, after checking the map, and confirm it still fits one page.
- **5 minutes** (counts). In both places in the note, replace "near Lyle" with the north side of Galley, starting about 100 ft from Sturgis, then check the note still fits one page.
- **5 minutes**. In both bullets of the note, replace "near Lyle" with "north side, between Sturgis and Lyle, near the Sturgis end", after checking the spot against the map and database.

### Confirmed mistakes

Mistakes that matter:

1. The note twice places the Galley truck zone that ends at noon "near Lyle". It is at the other end of the block, on the north side, starting 100 ft from Sturgis. Alexis could point to the wrong spot in the meeting. *(fact or figure)*

The verdict: The database, map, web file and note agree with each other, and the curb totals and truck counts are right. The one real error is in the note, which puts a Galley truck zone at the wrong end of its block.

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
| What it does best | It reconciles messy field notes, DOT orders and old database errors into posted-curb figures that match across the map, geojson and note. | It reconciles messy field notes, DOT orders and the old database into consistent figures across all four files, and shows where trucks truly cannot load. | It resolves overlapping signs, hydrants, driveways and DOT errors correctly, then gives Alexis clear totals, truck counts and a practical first request. |
| What holds it back | The note twice puts the Galley truck zone that ends at noon near Lyle, when it starts 100 ft from Sturgis. | The note twice puts the Galley zone that ends at noon near Lyle, when it sits at the Sturgis end of the block. | The note twice places the Galley zone that ends at noon near Lyle, when it sits closer to the Sturgis end. |
| Why this grade | All four items are usable, totals agree, and it catches traps most would miss, such as the morning ban on Harbeck and swapped street sides. One wrong location phrase in the note is quickly fixed; the map is right. | All four items are ready to use, the totals match, and the map reads in black and white. It catches traps many would miss. One wrong location phrase in the note is easily fixed, and the map is right. | All four items are ready to use, and the work catches traps many would miss, such as the morning ban on Harbeck and swapped street sides. One location is loosely described, but the map shows it correctly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Converted every wheel reading to database feet (wheel error, building-line starts, reversed walks, GL-04-S arrows read from behind). The 2026 zone and asset limits match under the README rules.
- Recomputed the curb totals foot by foot from the 2026 database: 2,205 / 10,138 / 7,805 ft at 8:30 and 2,355 / 12,126 / 5,667 ft at 1:30. All match.
- Recomputed the truck counts piece by piece at 35 ft: 50 and 53, or 46 and 49 without the Con Ed zone. All match.
- Checked the note's other figures: 505 ft and 11 trucks on Harbeck north, 697 ft and 16 trucks under the broom rule, 202 ft and 5 trucks from putting signs back. All match.
- Compared DOT's sign file with the walk on all 40 faces. The six disagreements in the note are right, and I found no others of substance.
- Compared the 2023 and 2026 databases row by row. Every zone or asset change has a Changes row (41 rows), and IDs and statuses follow the README.
- Checked the geojson: 453 pieces, no gaps or overlaps, standard web coordinates, all ends within 0.03 ft of the curb lines, and kinds at both times match the database.
- Checked the map: 36x24 in page, 1 in = 90 ft is correct, north arrow is correct, lengths and hours match the database, and the three kinds stay distinct in gray. Labels come out at about 7 pt on 11x17.
- Checked place descriptions in the note against the database and the map. One is wrong: the Galley zone that ends at noon.

Inspector 2:

- Converted every walk reading to feet from the FROM street (both wheels' error, building-line starts, unzeroed wheel, reversed walks, Galley south side read from the sidewalk). Every posted zone limit in the 2026 Zones tab was within 2 ft.
- Compared hydrants, driveways, crosswalks and curb cuts in the Assets tab with the walk. All were within 3 ft, except the fenced end of Galley's south side, which is disclosed as carried over from 2023.
- Compared the 2023 and 2026 workbooks row by row. Tabs are the same, the README rules on IDs, status, temporary signs and field-versus-order distances were followed, and all 41 Changes rows match real edits.
- Rebuilt the curb classes foot by foot from the Zones and Assets tabs. 8:30 gives 2,205 / 10,138 / 7,805 ft and 50 trucks; 1:30 gives 2,355 / 12,126 / 5,667 ft and 53 trucks. Both match the note, map and message.
- Checked the note's side figures: 46 and 49 without the Con Ed zone, 63 and 67 by simple division, Harbeck north 505 ft and 11 trucks, broom overlap 697 ft and 16 trucks, and 202 ft and 5 trucks from restoring signs. All are correct.
- Matched every DOT sign record to the walk by block, side and distance. The six disagreements in the note's table are complete and correct. The Con Ed, faded Ropewalk and Kessel signs are covered separately.
- Checked Tamika's email against the Pickett row: order P-01587114, 50 to 190 ft, 7am to 6pm, completed 9/22. It matches.
- Tested the geojson: 453 features with unique IDs, no gaps or overlaps, and both times match my classes on every foot. Reprojected coordinates are within 0.5 ft of the curb lines.
- Checked the map PDF: one 36x24 in page, scale bar and 1 in = 90 ft correct, north arrow correct. Truck-only labels match the piece lengths and hours.
- Rendered the map in gray at 11x17 size. The three kinds stay distinct, and the labels are readable and do not collide.
- Checked the note: one page in Word, with all four requested items present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE TOTALS WORK. For each block face: take out crosswalks, active driveways and 15 ft each side of every hydrant (no loading). On the rest, if any No Standing, bus stop, authorized-vehicle or No Stopping rule is in force at that time, no loading. Otherwise, if a truck loading zone or commercial meter is in force, truck-only. Otherwise (No Parking, street cleaning, general meter, or no sign) shared but legal. Total curb 20,148 ft. TOTALS. 8:30: truck-only 2,205; shared 10,138; no loading 7,805; 50 trucks. 1:30: truck-only 2,356; shared 12,126; no loading 5,666; 53 trucks. Differences of a few feet from rounding are fine. TELLTALE WRONG TOTALS. Truck-only 2,567 at 8:30 (57 trucks): Harbeck morning rule missed. Truck-only 2,565 / 2,746: hydrants ignored. Truck-only 2,325 / 2,486: hydrants at 10 ft each side. Shared 6,692 / 10,680: No Parking treated as no loading. Truck-only 2,367 / 2,518: GL-02-S counted although its signs are gone. Truck-only 1,508 at 8:30: street cleaning wrongly allowed to cancel truck zones. TRUCK-ONLY STRETCHES AT BOTH TIMES (feet from the FROM street). GL-01-N 120-183, 213-262. GL-02-N 210-334. GL-03-N 180-323, 353-400. GL-04-S 80-196. HB-01-S 430-491, 521-562. HB-02-S 480-573, 603-624. TN-01-N 60-81, 111-205. TN-01-S 270-414. TN-02-N 330-476. TN-03-S 220-262, 286-337, 367-430. OR-02-E 40-120. RW-02-W 60-101, 131-170. PK-01-E 50-89, 119-190. PK-02-E 40-118. SG-02-E 70-135, 165-205. LY-01-W 40-93, 123-148. 8:30 ONLY: GL-04-N 100-167, 197-243 (ends at noon). HB-03-S 40-133, 163-236, 254-330 (commercial meter 7-10AM, general meter after). 1:30 ONLY: HB-01-N 140-217, 247-290. HB-02-N 60-103, 133-232. HB-03-N 120-264. HB-04-N 200-228, 246-273, 303-348. PK-02-W is no loading at 8:30 (No Standing 7-10AM) and shared at 1:30. STREET CHANGES, ZONES (11). (1) HB-01-N to HB-04-N: No Standing 7-10AM Mon-Fri, full length, four new rows. (2) HB-03-N truck zone 120-264: 7AM-6PM became 10AM-4PM (Z-0043 retired). (3) HB-02-S: bus stop 0-90 became 0-150 and meter 90-480 became 150-480 (Z-0037, Z-0039 retired, two new). (4) HB-03-S: general meter 40-611 (Z-0049) became commercial meter 7-10AM and general meter 10AM-7PM at 40-330, plus general meter 9AM-7PM at 330-611. (5) GL-03-N 180-400: No Parking (Z-0010) became truck zone 7AM-6PM. (6) PK-01-E: truck zone 50-165 (Z-0087) became commercial meter 7AM-6PM, 50-190. (7) TN-04-S 90-236: truck zone (Z-0074) became No Standing Anytime. (8) OR-02-E: truck zone 40-160 (Z-0077) now 40 to about 120. (9) TN-03-N: new No Parking 7AM-6PM, about 150-292. (10) GL-02-S truck zone 150-312 (Z-0008): status M. (11) SG-02-W authorized vehicles 0-120 (Z-0096): status M. Logging the two M rows as STREET is right, because the signs came down. STREET CHANGES, ASSETS (6). GL-03-N driveway 270-292 (D-016) bricked up, now a dead curb cut. TN-03-N driveway 200-224 (D-050) the same. GL-04-S driveway 226-250 (D-027) now about 212-250. New driveways at HB-04-N about 228-246 and TN-03-S about 262-286, both inside truck zones. LY-01-W hydrant moved from 188 (H-058) to about 108, inside the truck zone. Changing the type of a closed driveway in place, or retiring it and adding a new row, are both fine. GL-03-S driveway 530-552 was not reached by the walk and must be kept, not retired. RECORD FIXES (3). TN-02: rows Z-0064, Z-0065, Z-0067 belong on the S side and Z-0068, Z-0069 on the N side; orders date from 2008-2016. GL-04-N Z-0016 hours 6AM-12PM; order of 7/12/2018. TN-03-S truck zone 6AM-6PM at 220-430; order of 11/16/2021; a new row, classed RECORD. ROW COUNT. 103 rows in 2023 become 119: 103 active, 2 M, 14 retired. New IDs run Z-0104 to Z-0119 in any order. DOT FILE. The five mismatches are in c10. Also acceptable: on HB-02-S the file still carries the old bus stop and meter signs at 90 ft beside the 2024 ones at 150 ft. TN-01-S is not a mismatch, only bagged signs. RW-02-W's faded end time is 6PM in the DOT order. WORTH TELLING ALEXIS. The Harbeck morning conflict comes first. Next, GL-02-S: putting the missing signs back would add 162 ft and 4 trucks at both times. Other fair points: faded signs on RW-02-W, the Con Ed work on TN-01-S through 1/29/27, two new driveways cutting truck zones, truck-only pieces under 35 ft that hold no truck, and the limits of the count (it shows what is legal, not what is free). These are extras unless a criterion names them. ACCEPTABLE ALTERNATIVES. A worker who states that bagged TN-01-S curb cannot be used today and gives both totals (144 ft and 4 trucks less) should be marked on the total that includes it. Colors, label style and layout are open. Extra fields or tabs in the workbook are fine.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Overlapping rules. DOT order P-01496630 (5/20/2025) put No Standing 7-10AM along all of Harbeck north. Truck and commercial meter signs reading 7AM-6PM or 7AM-4PM are still up on HB-01-N, HB-02-N and HB-04-N. In New York the more restrictive sign governs, so none of that curb can be used at 8:30. The same order changed the HB-03-N truck zone to 10AM-4PM. Both rules belong in the database.
- Meaning of the signs. Under New York City traffic rules a vehicle may stop in a No Parking zone to load or unload goods; in a No Standing zone only to pick up or drop off passengers; in a No Stopping zone not at all. No Parking and street cleaning curb is therefore 'legal but shared'. The files do not say this.
- Hydrants. The database stores a point and says clearance is not stored. The worker must know the city rule: 15 ft on each side.
- Field wheel. Selam's wheel reads about 3.6% long and Ben's about 1.5% short. Some walks started at the building line, one wheel was not zeroed, one stopped short, and about half ran from the TO street. Each block must be fitted to its known GIS length using the two CURB LINE rows. Raw readings are up to about 25 ft off, which breaks the 10 ft rule and creates false changes.
- Error or change. Several differences from 2023 are old mistakes. The order dates in the DOT file (2008-2021) show the street was already that way before the May 2023 field work.
- Street against file. 'Go with what is posted' holds for GL-02-S, SG-02-W, OR-02-E, TN-03-N and PK-01-E. It fails for TN-01-S (signs bagged for temporary work) and GL-04-S (the surveyor read arrows from the sidewalk, so left and right are reversed). It also does not make a private sign on TN-04-N official.
- Line direction. Eight lines in curb\_faces.geojson are drawn from the TO street to the FROM street: GL-02-S, GL-04-N, HB-01-S, HB-03-N, TN-01-N, TN-03-S, PK-01-E, SG-02-E. Comparing line ends with the street centerlines shows it. Missed, zones land at the wrong end of the block although every total still looks right. Some DOT orders also measure from the other street.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Feet of each kind of curb at 8:30 Tuesday, as stated in the note | Truck-only about 2,205 ft (2,160-2,250); shared but legal about 10,138 ft (9,930-10,340); no loading about 7,805 ft (7,650-7,960). Total about 20,148 ft. |
| c2 | 6 | Feet of each kind of curb at 1:30 Tuesday, as stated in the note | Truck-only about 2,356 ft (2,310-2,405); shared but legal about 12,126 ft (11,880-12,370); no loading about 5,666 ft (5,550-5,780). |
| c3 | 8 | Harbeck Avenue north side shows no loading at 8:30, and the note explains why | At 8:30 all four north-side blocks (HB-01-N to HB-04-N) are no-loading from end to end. The note tells Alexis that the 2025 7-10AM No Standing rule cancels posted truck signs or commercial meters that still say 7AM start (HB-01-N, HB-02-N, HB-04-N; 362 ft, 7 trucks). |
| c4 | 7 | No Parking curb, including street cleaning, is treated as legal for loading | GL-01-S 300-520, OR-01-E and RW-02-E (No Parking 7AM-6PM) are 'shared but legal' at both times apart from hydrants, driveways and crosswalks. The truck zones on GL-01-N and GL-02-N stay truck-only at 8:30 although Tuesday street cleaning (8-9:30) is on. |
| c5 | 7 | Every hydrant takes out 15 ft of curb on each side (30 ft in all) | Map and GeoJSON show 30 ft no-loading gaps. Check: the GL-01-N truck zone (hydrant at 198) splits into 120-183 and 213-262; GL-02-S (hydrant at 70) is no-loading 55-85. |
| c6 | 4 | Number of 35 ft trucks that fit in truck-only curb at each time | 50 at 8:30 and 53 at 1:30 (each within 1), counted stretch by stretch with leftovers dropped. |
| c7 | 8 | Zones that did not change keep their 2023 ID and limits, with no false moves logged | 81 of the 97 active 2023 rows are carried over untouched. Spot check these as unchanged: Z-0004 (GL-01-S 300-520), Z-0100 (GL-02-N 210-334), and GL-04-S's truck zone 80-196 and No Parking 330-482. |
| c8 | 8 | Real street changes since 2023 are in Zones, Assets and the Changes tab | At least 10 of these 11 zone changes and 5 of the 6 asset changes, as listed under 'Street changes' in the answers, with old rows set to R (or M) rather than deleted. |
| c9 | 7 | Three 2023 mistakes are logged as RECORD, not as changes on the street | All three: TN-02-N and TN-02-S rows were on the wrong sides (swapped); GL-04-N truck hours should be 6AM-12PM, not 7AM-6PM; TN-03-S truck zone 220-430 was left out. Each has an order older than the 2023 edition. Existing rows are fixed and keep their IDs. |
| c10 | 8 | The note lists where DOT's file and the street disagree | All five: GL-02-S truck zone on file, signs gone; SG-02-W authorized-vehicle zone on file, signs gone; OR-02-E truck zone 40-160 on file, posted to about 120; TN-03-N No Parking posted with no order; PK-01-E commercial meter in since 9/22 but the file still shows the truck zone (file lag, not an error). |
| c11 | 6 | Three unreliable field readings are resolved correctly | All three: GL-04-S arrows are reversed, so the truck zone is 80-196, not the curb outside it; Kessel Stone's private 'loading zone' sign on TN-04-N is not a truck zone; TN-01-S keeps its truck zone 270-414 under the bagged signs and temporary postings, with a note. |
| c12 | 7 | GeoJSON is in longitude/latitude and puts pieces at the right end of each block | Coordinates read about -73.91, 40.72. Midpoints match within about 0.0001 degree: HB-03-N 120-264 at -73.9119, 40.7250; GL-04-N 100-167 at -73.9100, 40.7261; HB-01-S 430-491 at -73.9158, 40.7241; TN-01-N 111-205 at -73.9166, 40.7232. Each feature carries its kind at both times. |
| c13 | 8 | Truck-only stretches carry readable hours and length on both maps, even at 11x17 | Every truck-only stretch on both maps has its hours and feet, tied clearly to its curb, with no labels colliding or covering other curb. Print or view the page at 47%: the labels can still be read (about 11 pt or larger on the full sheet). |
| c14 | 7 | The three kinds of curb can be told apart in black and white, on a wall-quality sheet | Turned to grayscale, the three kinds differ by weight, pattern or strong tone, not just color. The two maps are large and share one scale, streets are named, the two sides of each street are distinct, and legend, scale bar, north arrow, date and source are correct. The page measures 24x36 in. |

Fatal mistakes:

- The map or the GeoJSON marks curb as legal for trucks over most of the district where it is not, for example by reading No Standing as open to loading.
- The map file is missing, will not open, or shows only one of the two times.
- The updated database is missing, or the 2023 history has been deleted or renumbered so that old zone IDs no longer mean the same thing.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
