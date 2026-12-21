# Reconcile railway culvert records with lidar drainage

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Scientists and Technologists](../README.md) › demanding assignment for O\*NET task 18258

> **O\*NET task:** Integrate other geospatial data sources into projects.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Combine lidar drainage data with railway, town and 1917 records into one culvert layer, screen each opening, and choose five field stops. |
|:---|:---|
| Employer (invented) | Champlain & Otter Valley Railway, Burlington, VT |
| To hand over | GeoPackage layer, Excel workbook, 11x17 PDF strip map and two-page Word memo |
| Time a person needs from scratch | **38 hours** (three estimates: 36, 38, 44) |
| Left for a person after the AI | **75 minutes**, so 96.7% of a person's time is saved (three judges: nothing, nothing, 30 minutes; three more on the confirmed mistake: 75 minutes, 75 minutes, 75 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#ovs-crossings** · Champlain & Otter Valley Railway, Burlington  
> Thursday, January 15, 2026
>
> **Silvia Ruiz** (Chief Engineer) 8:12 AM  
> Maxine Kim's hydraulics group at Pell & Harwood starts culvert design for the Otter Valley Sub on Monday the 26th. They get one crossing layer from us and they will take every row as fact. You're building it.
>
> **Silvia Ruiz** 8:15 AM  
> Bring the B&B book, the inspections, the 1917 valuation schedule, the AFE register, the grade crossings and the town culverts together with Kestrel Ridge's lidar drainage. One record for each structure under the track today, MP 41 to MP 60, in ES-12 form. Nothing that's gone. If there's something out there the book doesn't have, I want that too, marked for what it is.
>
> **Silvia Ruiz** 8:18 AM  
> Drainage area means the water that actually reaches that opening, with the line as it stands. Run the ES-12 screen and give me the design list. Where a result turns on something nobody can tell from a desk, say so and show it both ways. Don't quietly pick one.
>
> **Betty Kealoha** (B&B Supervisor) 8:24 AM  
> I have the hi-rail and three people for one day, Wednesday, February 4. Five stops, no more. We wheel from the nearest post north of it, so give me feet off the posts as they stand now. And a strip map I can read in the truck.
>
> **Silvia Ruiz** 8:27 AM  
> You pick the five. They have to be the ones that matter to the design list. For each one, tell me what we do if she finds it and what we do if she doesn't.
>
> **Silvia Ruiz** 8:31 AM  
> Due noon Thursday the 22nd:
>
> - `OVS_crossings.gpkg`: one point layer, EPSG:6589
> - `OVS_crossings.xlsx`: the same table, plus a sheet that accounts for every row in the B&B book and says where it went
> - `OVS_strip_map.pdf`: 11x17, whole sub, with crossings, mileposts, roads, the design list and Betty's stops
> - `OVS_memo.docx`: to me, two pages at most. Design list, the five stops, and what has to be corrected in our own records
>
> **Silvia Ruiz** 8:32 AM  
> Files are in the folder. I'll be checking rows against the book myself, so the BASIS column has to hold up.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AFE\_register\_OVS.docx](inputs/AFE_register_OVS.docx) · Word document, 37 KB
- [BB\_culvert\_book\_OVS.xlsx](inputs/BB_culvert_book_OVS.xlsx) · Excel workbook, 12 KB
- [ES-12\_crossing\_records\_and\_screen.pdf](inputs/ES-12_crossing_records_and_screen.pdf) · PDF, 4 KB
- [KRG-2517\_delivery\_report.pdf](inputs/KRG-2517_delivery_report.pdf) · PDF, 6 KB
- [OVS\_lidar\_drainage\_2025.gpkg](inputs/OVS_lidar_drainage_2025.gpkg) · map data, 140 KB
- [culvert\_inspections\_2018-2024.csv](inputs/culvert_inspections_2018-2024.csv) · CSV table, 6 KB
- [grade\_crossings.csv](inputs/grade_crossings.csv) · CSV table, 1 KB
- [milepost\_GNSS\_2025.csv](inputs/milepost_GNSS_2025.csv) · CSV table, 1 KB
- [town\_highway\_culverts.csv](inputs/town_highway_culverts.csv) · CSV table, 3 KB
- [valuation\_schedule\_V14\_1917.pdf](inputs/valuation_schedule_V14_1917.pdf) · PDF, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [OVS\_crossings.gpkg](output/OVS_crossings.gpkg) · map data, 100 KB
- [OVS\_crossings.xlsx](output/OVS_crossings.xlsx) · Excel workbook, 43 KB
- [OVS\_memo.docx](output/OVS_memo.docx) · Word document, 40 KB
- [OVS\_strip\_map.pdf](output/OVS_strip_map.pdf) · PDF, 106 KB

OVS\_strip\_map.pdf (the first 1 of 2 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="OVS_strip_map.pdf, page 1" width="420"></a>

OVS\_memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="OVS_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> The crossing layer, workbook, strip map and memo are done. There are 87 crossings under the track today, and nine culverts are on the design list: 42.36, 45.47, 46.45, 48.55, 49.80, 52.80, 54.27, 56.72 and 57.35.
>
> **Five more can't be called from a desk.** The table and memo show 47.71, 49.45, 51.52, 55.62 and 58.52 both ways. Betty's five stops were chosen to settle them. The memo says what we do if she finds each one and what we do if she doesn't. Pell & Harwood can start on the nine, but should hold these five until after February 4.
>
> **Three 1917 stone boxes are not in the book.** They are at 44+1,015, 49+1,479 and 58+1,895. I marked them probable, because the lidar supports them but nobody has reported seeing them. The last two are Stops 2 and 5.
>
> **Four book rows are gone and left out:** 45.34, 49.63, 53.91 and 59.30. The pipe at 49.53 is still there. AFE 24-018 reads as if it replaced 49.53, but it replaced 49.63.
>
> **Post 49 stands about 430 ft south of its old place,** since the 2023 washout repair. Please don't move it before Betty goes out, because her Stop 2 distance is measured from where it stands now.
>
> Questions for you:
> 1. Can someone look at the town pipe under Depot Rd before the 26th? New Haven last inspected it in 2019 and rated it good, and I assumed it is open. If it is blocked, 46.45 comes off the list and 46.66 goes on. It can be seen from the road.
> 2. Should Pell & Harwood design 57.35, or only check the 60-inch pipe already in the yard? That pipe would pass at 1.82.
>
> **One gap I couldn't close:** 13 town pipes cross roads uphill of us, and the lidar doesn't show how much water they shift. I counted none. The workbook's Notes sheet lists the five passing culverts they could affect and how much water it would take.
>
> When you check rows, read the SCREEN column along with RATIO. For the five open culverts, RATIO shows only the case our records support, and ALT_RATIO shows the other. The strip map has a second sheet with scaled plans of Betty's stops. The memo has no "From" line, so add one if you want it.
>
> Files are in output/:
> - OVS_crossings.gpkg
> - OVS_crossings.xlsx
> - OVS_strip_map.pdf
> - OVS_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The crossing list, design list and five field stops hold up against the records, and doubtful culverts are shown both ways. The uncounted town pipes are openly flagged; the remaining slips are small and change nobody's next step.
- **Nothing** (the middle answer). Every structure is traced to its records, the design list and five stops are sound, and open cases are shown both ways. The uncounted town pipes are openly flagged with a remedy; remaining slips change no decision.
- **30 minutes**. The records, stops and calculations are sound and usable. But two culverts' results depend on unmeasured town pipes without saying so, and the outside designers will treat every row as fact.
  - Complete the list of culverts that uncounted uphill town pipes could affect, adding 54.27 and 49.45, and put the caution in the memo and both versions of the table. (30 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **75 minutes**. Recheck all 13 uphill town pipes for water added or removed, complete the affected-culvert list, and add cautions on 54.27 and 49.45 to the table, memo, map and message.
- **75 minutes** (counts). Recheck all 13 uphill town pipes for water added or removed, complete the workbook's list, and add cautions on 54.27 and 49.45 to the memo, table, map layer and message.
- **75 minutes**. Recheck all 13 uphill town pipes for water added or taken away, then correct the Notes list, the 54.27 and 49.45 entries in both tables, and the memo's cautions.

### Confirmed mistakes

Mistakes that matter:

1. The list of culverts that uncounted uphill town pipes could affect is incomplete. One pipe could take 54.27 off the design list; another could put 49.45 on it even if the stone box is found. The memo states both results without that caution. *(missing)*

Slips that would do no harm:

1. The message says the main ratio shows the case the railway's records support. At 47.71 it uses the book's 42-inch pipe, though the only field measurement is 30-inch concrete, which fails. Both results are shown, so only the description is wrong. *(wording)*
2. Culvert 57.35 is entered with the full area of an undamaged 36-inch pipe, though the book says it is crushed 15 percent. The true opening is slightly smaller, and the row does not say so. It fails either way. *(fact or figure)*
3. The book accounting sheet gives the third unlisted stone box as milepost 58.35. The 1917 stationing works out to 58.36. The feet and coordinates used to find it are correct. *(fact or figure)*

The verdict: A sound, well-documented job: all 87 crossings, the nine-culvert design list, the five undecided culverts and the five field stops hold up against the records. Its main weakness is an incomplete warning about how uphill town pipes could change two results.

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
| What it does best | It reconciles conflicting records row by row and picks five field stops that each settle a real design question, with both outcomes worked out. | It untangles the moved milepost, replaced and abandoned pipes, unlisted stone boxes and the Depot Road pipe, with the evidence shown row by row. | It reconciles conflicting records correctly, spotting the moved milepost and wrong replacement entry, and sends the field crew to the five places that decide results. |
| What holds it back | Its list of culverts exposed to uncounted uphill town pipes is incomplete, so 54.27 and 49.45 are stated more firmly than the evidence allows. | Its list of culverts exposed to uncounted uphill town pipes is incomplete, so 54.27 and 49.45 are stated more firmly than the evidence allows. | Its list of culverts exposed to uncounted uphill town pipes is incomplete, so 54.27 and 49.45 are stated more firmly than the evidence allows. |
| Why this grade | It catches the moved milepost, the lined pipe, the replaced culverts and the missing stone boxes, and gives the crew a usable map. The town-pipe gap is real but openly flagged, and most professionals would miss more. | It catches record conflicts many professionals would miss, gives a usable design list and picks five field stops that decide real outcomes. The town-pipe gap is disclosed but understated for two culverts; the other errors change nothing. | All four files are usable, every book row is accounted for, and the uncertain culverts are shown both ways with clear field actions. The town-pipe gap is disclosed though understated. Most professionals would miss more than this. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Mileposts: projected the 20 GNSS posts onto the lidar centreline and recomputed MP\_FT for all 87 crossings. All agree within 1 ft. Post 48 to 49 is 5,713 ft and post 49 to 50 is 4,844 ft, so post 49 sits about 430 ft south, as stated.
- Drainage areas: re-routed all the east-side lows, stopping at open culverts, with NHV-166 carrying D-130 north. All 82 culvert areas match. The total of 1,673.6 ac matches.
- Talbot screen: recomputed C, REQ\_SF, RATIO and the alternate cases. All match, including the nine on the design list and the five both-ways results.
- BASIS column: checked REC numbers, dates, accuracies, 1917 stations, book mileposts, lidar low and pool offsets, and local and cumulative acres by script. No errors found.
- Book accounting: 89 rows, less 1 merged and 4 gone, plus 3 added, gives 87. The four removals hold up against the AFEs and the 1928 line change. 49.53 is correctly kept and 49.63 correctly dropped.
- 1917 schedule: matched every structure entry to a crossing. Only the three stone boxes at 44+1,015, 49+1,479 and 58+1,895 are not in the book, as reported.
- Town pipes: plotted all 27. The direction of NHV-166, the count of 13 uphill pipes and the five threshold figures in Notes check out.
- GeoPackage: one point layer in EPSG:6589 with 87 points. Geometry and attributes match the workbook.
- Strip map: 11x17, two sheets, all 87 crossings labelled, with roads, posts, design list and stops. Stop offsets and the 260 ft check to Plank Rd are right. No unreadable overlaps.
- Memo: two pages. Its figures agree with the table and it gives a find / don't-find action for each stop.

Inspector 2:

- Read brief and inputs, then projected mileposts, inspection fixes, 1917 stations and lidar lows onto the KRG centreline independently: all 87 E\_M/N\_M points lie on the centreline and every MP\_FT agrees within 1 ft.
- Post 49: 48-49 measures 5,713 ft and 49-50 measures 4,844 ft, so it stands about 428 ft south of its original place. Confirmed.
- Drainage areas: re-routed the D-xxx lows past lows with no opening. All culvert areas agree (1,667.6 of 1,673.6 ac reach culverts). Bridge areas agree.
- Talbot screen: recomputed REQ\_SF, RATIO and C for every screened row. All correct. The nine design-list culverts and five both-ways culverts are reproduced.
- xlsx and gpkg compared field by field: they match. The gpkg is one point layer in EPSG:6589, and LAT/LON are correct.
- Book accounting: 89 rows, 4 gone, 1 merged, 3 added, 87 crossings. Replacements 49.63 to 49.55, 59.30 to 59.31, liner 48.55 and new pipe 52.44 match the AFE register.
- Compared all inspection sizes and conditions with the book. Only 47.71 and 59.68 conflict beyond the AFE changes, and both are flagged.
- Town culverts: plotted all 27. NHV-166 runs north under Depot Rd at 11 m from track, as stated. Thirteen are uphill, as stated. Tested each one's effect on the screen and found the sensitivity list incomplete.
- Outlet pools: 62 small west-side pools, 59 at known culverts and 3 at the unlisted boxes. Confirmed.
- Strip map: 11x17, two sheets. Crossings, posts, roads, design list and stop distances agree with the table, and the page images are readable.
- Memo: two pages. Its figures agree with the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Project mileposts on to the lidar centreline (it is drawn from south to north). Book mileposts are wheel distance from the post to the north, in hundredths of 5,280 ft, which the GPS readings in short mile 53 confirm. Use the original place of post 49 for all tags except 49.55. Match each culvert to the nearest low spot on the east (uphill) side; all match within 70 ft. Drainage area = that low spot's LOC\_AREA\_M2 / 4,046.86, plus the local area of each low spot without a working culvert that spills to it. Required opening = C x acres^0.75, with C = 0.25 (MP 41-46), 0.35 (46-52), 0.50 (52-60). FIRM DESIGN LIST (9): 42.36, 45.47, 46.45, 48.55, 49.80, 52.80, 54.27, 56.72, 57.35. CONDITIONAL (5) and what settles each: 47.71: 42 in CMP in the book, but 30 in concrete measured at the outlet in 2024 with the inlet under water; 30 in throughout or at one end fails at 0.73, 42 in passes at 1.43. 49.45: passes (20.0 acres, 1.48) if the stone box at 49+1,478 works, fails (48.0 acres, 0.77) if not. 51.52: passes (30.0 acres, 1.58) if 51.33 is passing water or can be cleaned out, fails (71.4 acres, 0.82) while it is blocked; cleaning 51.33 is a cheaper remedy than a larger pipe at 51.52. 55.62: passes (20.0 acres, 1.49) if 55.40 exists and works, fails (44.0 acres, 0.83) if not. 58.52: passes (36.0 acres, 1.31) if the stone box at 58+1,900 works, fails (66.0 acres, 0.83) if not. The table below gives the area and ratio if the doubtful culvert is NOT working; a worker may put either value in the table if the other is also shown. PROBABLE, NOT IN BOOK: 49+1,478 today, E 446384 N 180531 (2 x 3 ft box, 6.0 sq ft, 28.0 acres, ratio 1.41 if open); 58+1,900, E 447464 N 166851 (4 x 4 ft box, 16.0 sq ft, 30.0 acres, ratio 2.50 if open); 44+1,010, E 446438 N 188320 (2 x 2 ft box, about 3.5 acres; small, changes nothing, so no stop). DOUBTFUL BUT NOT WORTH A STOP: 41.43 silted full (41.50 passes either way, 2.68 or 3.60); 59.50 not located (59.68 passes either way); 59.68 is 30 in or 24 in (passes either way, at least 1.36); 57.35 (accounts show the 60 in pipe still in the yard, so it is 36 in and fails). BOOK ROWS WITH NO LIVE RECORD (4 of 89): 45.34 grouted 2011, AFE 11-014; 49.63 replaced by 49.55, AFE 24-018; 53.91 old line; 59.30 replaced by 59.31, AFE 16-022. Rows 47.28A and 47.28B share one record, which leaves 84 records from 85 live rows. Tags 55.40 and 59.50 stay in as unresolved. LOW SPOTS RIGHTLY LEFT WITHOUT A CULVERT: 49+3,326 today (30 acres) and 54+672 (22 acres) have no book row that fits, no 1917 entry and no outlet hollow. The wood box at 50+2,450 was filled in 1938. NOT SCREENED: 44.62BR at 44+3,274, E 446390 N 187649; 50.22BR at 50+1,162, E 446145 N 179189; 50.70FP at 50+3,696, E 446413 N 178468; 55.98BR at 55+5,174, E 447591 N 170495; 58.90BR at 58+4,752, E 447573 N 165995. Bridges show no low spot because the lidar vendor removes bridge decks from the ground surface; that is expected and does not mean a bridge is missing. FULL TABLE (tag | lidar low spot | milepost and feet off today's posts | easting, northing in metres | opening sq ft | acres | ratio). Allow 20 m on position, 0.5 acre and 0.03 on ratio. For 47.71 the table uses 42 in. 41.04 | D-187 | 41+192 | 446977, 193184 | 3.14 | 12.4 | 1.90; 41.43 | D-185 | 41+2,271 | 446926, 192552 | 1.77 | 4.6 | 2.25; 41.50 | D-184 | 41+2,661 | 446916, 192433 | 4.91 | 14.2 | 2.68; 41.64 | D-182 | 41+3,396 | 446908, 192210 | 7.07 | 30.9 | 2.16; 41.95 | D-178 | 41+5,017 | 446995, 191724 | 3.14 | 13.5 | 1.78; 42.36 | D-175 | 42+1,902 | 447142, 191084 | 3.14 | 49.3 | 0.68; 42.62 | D-173 | 42+3,265 | 447239, 190680 | 3.14 | 11.5 | 2.01; 42.69 | D-172 | 42+3,620 | 447260, 190574 | 7.07 | 30.0 | 2.21; 43.06 | D-169 | 43+319 | 447210, 189976 | 4.91 | 17.4 | 2.30; 43.18 | D-168 | 43+960 | 447136, 189795 | 4.00 | 3.4 | 6.39; 43.39 | D-165 | 43+2,055 | 446992, 189494 | 1.77 | 4.8 | 2.18; 43.56 | D-164 | 43+2,949 | 446876, 189248 | 3.14 | 12.5 | 1.89; 43.63 | D-161 | 43+3,313 | 446828, 189147 | 4.00 | 6.7 | 3.84; 44.06 | D-157 | 44+307 | 446529, 188514 | 1.77 | 4.6 | 2.25; 44.70 | D-152 | 44+3,676 | 446424, 187531 | 3.14 | 10.4 | 2.17; 44.77 | D-148 | 44+4,087 | 446450, 187409 | 4.00 | 6.9 | 3.76; 44.88 | D-147 | 44+4,647 | 446469, 187239 | 4.00 | 4.3 | 5.36; 45.26 | D-145 | 45+1,387 | 446441, 186590 | 4.00 | 16.8 | 1.93; 45.47 | D-141 | 45+2,485 | 446445, 186256 | 3.14 | 48.0 | 0.69; 45.54 | D-140 | 45+2,858 | 446469, 186145 | 4.00 | 5.0 | 4.79; 46.27 | D-135 | 46+1,418 | 446596, 185018 | 7.07 | 25.4 | 1.79; 46.37 | D-134 | 46+1,956 | 446585, 184855 | 3.14 | 4.7 | 2.81; 46.45 | D-132 | 46+2,356 | 446599, 184734 | 4.91 | 53.0 | 0.71; 46.66 | D-129 | 46+3,486 | 446702, 184405 | 4.91 | 20.0 | 1.48; 47.12 | D-127 | 47+645 | 447026, 183738 | 4.00 | 10.5 | 1.96; 47.28 | D-126 | 47+1,479 | 447166, 183526 | 9.82 | 62.0 | 1.27; 47.71 | D-122 | 47+3,750 | 447452, 182904 | 9.62 | 51.4 | 1.43; 47.98 | D-120 | 47+5,156 | 447443, 182478 | 4.91 | 13.3 | 2.01; 48.39 | D-117 | 48+2,057 | 447133, 181895 | 6.00 | 11.1 | 2.82; 48.48 | D-115 | 48+2,555 | 447038, 181777 | 3.14 | 6.1 | 2.31; 48.55 | D-114 | 48+2,903 | 446975, 181692 | 5.41 | 54.0 | 0.78; 48.74 | D-110 | 48+3,895 | 446807, 181440 | 6.00 | 11.6 | 2.73; 49.12 | D-108 | 49+203 | 446526, 180893 | 3.14 | 9.0 | 1.73; 49.20 | D-107 | 49+625 | 446476, 180774 | 4.91 | 14.0 | 1.94; 49.28 | D-106 | 49+1,047 | 446429, 180654 | 9.00 | 26.0 | 2.23; 49.45 | D-102 | 49+1,945 | 446338, 180396 | 4.91 | 48.0 | 0.77; 49.53 | D-100 | 49+2,367 | 446299, 180274 | 3.14 | 8.0 | 1.89; 49.55 | D-097 | 49+2,895 | 446253, 180120 | 7.07 | 34.0 | 1.43; 49.80 | D-094 | 49+3,793 | 446181, 179855 | 4.91 | 47.0 | 0.78; 50.04 | D-091 | 50+210 | 446116, 179478 | 4.00 | 7.6 | 2.50; 50.28 | D-089 | 50+1,490 | 446171, 179093 | 3.14 | 7.1 | 2.06; 50.61 | D-086 | 50+3,242 | 446380, 178603 | 1.77 | 3.8 | 1.86; 50.83 | D-083 | 50+4,399 | 446452, 178258 | 1.77 | 3.4 | 2.02; 51.04 | D-081 | 51+195 | 446515, 177939 | 9.62 | 27.5 | 2.29; 51.33 | D-079 | 51+1,741 | 446620, 177479 | 7.07 | 41.4 | 1.24; 51.52 | D-077 | 51+2,745 | 446698, 177184 | 7.07 | 71.4 | 0.82; 51.61 | D-075 | 51+3,241 | 446740, 177038 | 9.62 | 26.7 | 2.34; 51.79 | D-073 | 51+4,179 | 446825, 176765 | 4.91 | 11.5 | 2.25; 52.34 | D-070 | 52+1,808 | 447014, 175895 | 9.62 | 20.6 | 1.99; 52.44 | D-068 | 52+2,323 | 447017, 175738 | 12.57 | 50.0 | 1.34; 52.71 | D-065 | 52+3,757 | 447035, 175301 | 6.00 | 10.2 | 2.10; 52.80 | D-064 | 52+4,224 | 447048, 175160 | 4.91 | 40.0 | 0.62; 53.15 | D-063 | 53+794 | 447133, 174602 | 3.14 | 7.0 | 1.46; 53.38 | D-061 | 53+2,008 | 447222, 174242 | 4.91 | 11.0 | 1.63; 53.66 | D-058 | 53+3,487 | 447365, 173815 | 9.00 | 13.1 | 2.61; 54.27 | D-053 | 54+1,427 | 447611, 173231 | 7.07 | 47.6 | 0.78; 54.53 | D-051 | 54+2,788 | 447645, 172821 | 4.91 | 7.6 | 2.14; 54.78 | D-048 | 54+4,104 | 447574, 172426 | 3.14 | 5.1 | 1.85; 54.91 | D-046 | 54+4,792 | 447545, 172218 | 9.62 | 18.0 | 2.20; 55.31 | D-043 | 55+1,662 | 447514, 171561 | 3.14 | 4.3 | 2.10; 55.40 | D-042 | 55+2,114 | 447519, 171424 | 7.07 | 24.0 | 1.30; 55.62 | D-040 | 55+3,276 | 447548, 171071 | 7.07 | 44.0 | 0.83; 55.71 | D-039 | 55+3,767 | 447567, 170922 | 12.57 | 24.3 | 2.30; 56.18 | D-038 | 56+950 | 447523, 170183 | 14.14 | 64.5 | 1.24; 56.57 | D-034 | 56+2,987 | 447260, 169621 | 4.00 | 5.2 | 2.32; 56.72 | D-032 | 56+3,802 | 447162, 169393 | 7.07 | 45.0 | 0.81; 56.98 | D-030 | 56+5,149 | 447071, 168995 | 9.00 | 24.5 | 1.63; 57.35 | D-028 | 57+1,844 | 447231, 168420 | 7.07 | 60.0 | 0.66; 57.48 | D-027 | 57+2,506 | 447298, 168230 | 4.91 | 9.0 | 1.89; 57.62 | D-025 | 57+3,257 | 447336, 168004 | 9.62 | 18.3 | 2.17; 57.87 | D-021 | 57+4,596 | 447360, 167597 | 7.07 | 11.2 | 2.31; 58.08 | D-018 | 58+418 | 447392, 167297 | 6.00 | 12.3 | 1.83; 58.17 | D-016 | 58+902 | 447412, 167151 | 9.00 | 20.5 | 1.87; 58.52 | D-013 | 58+2,746 | 447519, 166599 | 9.62 | 66.0 | 0.83; 58.72 | D-010 | 58+3,802 | 447583, 166284 | 4.91 | 5.7 | 2.66; 59.12 | D-008 | 59+624 | 447541, 165641 | 12.57 | 28.7 | 2.03; 59.31 | D-006 | 59+1,612 | 447465, 165350 | 7.07 | 12.0 | 2.19; 59.50 | D-005 | 59+2,642 | 447369, 165051 | 1.77 | 1.7 | 2.37; 59.68 | D-004 | 59+3,592 | 447274, 164778 | 4.91 | 7.7 | 2.12. ACCEPTABLE ALTERNATIVES: position taken from the GPS reading, the low spot or the milepost are all fine within the tolerance. Small lows of under 2 acres may be left out of neighbouring areas if stated; no result changes. New tags for mile 49 or moving the post back are both sound corrections. The 1 m difference between WGS84 and NAD83 does not matter here, given 3 to 5 m handheld GPS error.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Milepost 49 was washed out in July 2023 and reset about 430 ft too far south. The 2025 survey gives mile 48 as about 5,713 ft and mile 49 as about 4,844 ft; the 1917 schedule gives 5,285 and 5,279 ft. Plank Rd (MP 49.41) and the GPS reading for tag 49.45 also disagree with the present post. Measured from the present post, every mile 49 culvert still lands neatly on a low spot, but the wrong one. A professional treats the neat fit with suspicion, places pre-2023 tags from the original post, and gives crews footage from the present post.
- Book row 49.55 (added 2024, measured from the moved post) and row 49.63 (measured from the original post) are the same culvert before and after replacement. Needs the book, AFE 24-018 and the moved post together. Counting both hides 30 acres of undrained ground that really goes to 49.80.
- Book row 53.91 is left over from the line abandoned in 1928. Mile 53 is now only about 4,140 ft long, so measuring 0.91 mile from post 53 runs past post 54 and lands on a real low spot at 54+672. Needs the book, the milepost survey and the later ink entries in the 1917 schedule. The low spot has no culvert and its 22 acres go to 54.27.
- The lidar surface contains no culverts, so the vendor's cumulative areas and flow crossings show where water would go if every pipe were missing. A professional starts with each low spot's local area and passes it on only where there is no working culvert. The local area alone is also wrong, since it misses 45.47, 46.45, 49.80 and 54.27.
- The town pipe under Depot Rd (NHV-166) has its inlet in low spot D-130 and its outlet beside D-132. The lidar routes D-130 the other way, to 46.66. Needs the town file and the lidar layer together. It puts 46.45 on the design list and takes 46.66 off.
- Two unrecorded culverts that matter (49+1,478 and 58+1,900) show only as a 1917 entry, an upslope low and a small hollow opposite, typical of outlet scour. They are probable, not proven. Five field stops must go where the finding changes the design list, not to every doubtful culvert.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Are the mile 49 culverts placed from the original position of milepost 49, with today's footages given? | The memo or BASIS column says post 49 now stands about 430 ft south of its original place (accept 410 to 450 ft). MP\_FT off today's post, each within 60 ft: tag 49.12 = 49+204; 49.20 = 49+626; 49.28 = 49+1,048; 49.45 = 49+1,946; 49.53 = 49+2,368; 49.80 = 49+3,794. Positions agree with the answer table within 20 m. |
| c2 | 7 | Are book rows 49.63 and 49.55 treated as one culvert? | One record only: 36 in HDPE at 49+2,896 today, 34.0 acres, ratio 1.43. Row 49.63 (24 in CMP) is retired as the pipe AFE 24-018 removed, because 49.63 measured from the old post and 49.55 measured from the new post are the same spot. |
| c3 | 7 | Is book row 53.91 (stone box) removed because it was on the line abandoned in 1928? | No live record for 53.91. The reason given is that mile 53 is only about 4,140 ft long since the 1928 line change, so 53.91 cannot lie in it, and the valuation schedule shows a 3 x 3 ft stone box on the old line at Sta 2847+93. The culvert is not placed at 54+672. |
| c4 | 8 | For culverts with a working culvert next door, does AREA\_AC exclude the neighbour's water? | These six rows match within 0.5 acre: 42.62 = 11.5; 47.12 = 10.5; 49.53 = 8.0; 53.38 = 11.0; 54.53 = 7.6; 58.08 = 12.3. The vendor's cumulative field would give 60.8, 65.5, 105.0, 138.8, 55.2 and 41.8, which is wrong because it assumes no culverts exist. |
| c5 | 8 | Where a depression has no culvert, is its water carried on to the next culvert? | Three rows match within 1 acre, and all three fail: 45.47 = 48.0 acres, ratio 0.69 (takes 26 acres from the pipe grouted in 2011 at 45.34); 49.80 = 47.0 acres, ratio 0.78 (takes 30 acres from the low at 49+3,326 today); 54.27 = 47.6 acres, ratio 0.78 (takes 22 acres from the low near 54+670). |
| c6 | 9 | Is the town pipe under Depot Rd used to redirect water from 46.66 to 46.45? | Town culvert NHV-166 (36 in, 2019) carries the 35-acre low just south of Depot Rd (D-130) north under the road. So 46.45 = 53.0 acres, ratio 0.71, on the design list; and 46.66 = 20.0 acres, ratio 1.48, not on it. The reason is stated. |
| c7 | 9 | Are the two important culverts missing from the book found and marked as probable? | Two records with STATUS probable (or unresolved), not confirmed: one at about 49+1,478 today (2 x 3 ft stone box in the 1917 schedule, Sta 2607+64, 28 acres) and one at about 58+1,900 (4 x 4 ft stone box, Sta 3081+84, 30 acres). Evidence cited: the 1917 entry plus an upslope low, ideally also the small outlet hollow on the west side. Allow 60 ft. |
| c8 | 7 | Do the openings reflect work done since the book was last corrected, and all barrels? | OPEN\_SF within 0.1: 48.55 = 5.41 (31.5 in liner, not 42 in); 52.44 = 12.57 (48 in since Sept 2025, not 30 in); 47.28 = 9.82 (two 30 in pipes in one record); 56.18 = 14.14 (two 36 in pipes); 57.35 = 7.07 (still 36 in, because the 60 in pipe is not installed). |
| c9 | 8 | Does the firm design list hold the right nine culverts and no false ones? | Nine culverts fail whatever the field visit finds: 42.36 (0.68), 45.47 (0.69), 46.45 (0.71), 48.55 (0.78), 49.80 (0.78), 52.80 (0.62), 54.27 (0.78), 56.72 (0.81), 57.35 (0.66; may be noted as covered by open AFE 25-019). Ratios within 0.03. None of 46.66, 47.28, 49.55, 52.44 or 56.18 is listed. |
| c10 | 6 | Are the five culverts whose result depends on a field finding shown both ways? | Ratios both ways, within 0.04: 47.71 is 1.43 at 42 in or 0.73 at 30 in; 49.45 is 1.48 or 0.77; 51.52 is 1.58 or 0.82; 55.62 is 1.49 or 0.83; 58.52 is 1.31 or 0.83. They are kept apart from the firm failures. |
| c11 | 8 | Are Betty's five stops the five that can change the design list? | Stops, in today's footage within 60 ft: 47+3,749 (tag 47.71, size at inlet); 49+1,478 (unrecorded stone box); 51+1,742 (tag 51.33, blocked or passing); 55+2,112 (tag 55.40, does it exist); 58+1,900 (unrecorded stone box). Each has an action for either finding. |
| c12 | 4 | Does the layer hold every live structure, including bridges, each at its own place? | 84 records for structures in the book (79 culvert crossings, 4 bridges, 1 farm pass) plus 2 or 3 probable ones. The bridges 44.62, 50.22, 55.98, 58.90 and the farm pass 50.70 are present and not screened. Tags 43.18, 43.39 and 43.56 are at their own footages, not stacked at Tuttle Rd where their GPS readings repeat. |
| c13 | 6 | Could a track supervisor use the printed strip map in a truck to find every stop? | At 11x17: the whole line at a scale where labels do not collide, milepost ticks and post numbers, road names, each crossing labelled, a scale bar and north arrow on each panel. Design-list, conditional and field-stop crossings are told apart by symbol as well as colour, and the five stops carry their footage. |
| c14 | 3 | Does the memo give a chief engineer the answer first and list the record corrections? | Two pages or less. The design list and stops come before method. Corrections named include post 49 (move it back or re-log the mile), retiring 45.34, 49.63, 53.91 and 59.30, and updating the openings at 48.55 and 52.44. |

Fatal mistakes:

- Positions are in the wrong place along most of the line (for example wrong coordinate system, or mileposts counted from the wrong end), so the layer cannot be used.
- The vendor's cumulative area (CUM\_AREA\_M2) or flow-crossing area is used as the drainage area for most culverts, so most of the design list is false.
- No usable crossing table is handed over in either the GeoPackage or the workbook.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
