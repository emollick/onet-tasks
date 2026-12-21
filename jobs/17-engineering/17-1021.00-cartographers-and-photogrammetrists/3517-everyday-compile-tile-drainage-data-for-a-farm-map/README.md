# Compile tile drainage data for a farm map

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Cartographers and Photogrammetrists](../README.md) › everyday assignment for O\*NET task 3517

> **O\*NET task:** Compile data required for map preparation, including aerial photographs, survey notes, records, reports, and original maps.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Combine a GPS survey, a 1974 tile map, a plow log, an air photo and old invoices into one mapped dataset of a farm's buried drain tile. |
|:---|:---|
| Employer (invented) | Fourmile Land & Farm Management, Des Moines, IA |
| To hand over | GeoPackage (lines, points and sources tables) and an 11 x 17 PDF check sheet |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Morris 160, tile compilation (farm 1147)**
>
> Hey,
>
> I'm over with the appraisal group starting tomorrow, so this one's yours. Sorry to leave it half started. Really I've only rounded up the sources.
>
> Laura Gibson has a contractor coming at the end of the month to price tiling the rest of the Morris quarter, and Silvia is drawing the drainage map for him. Before she can draw anything she needs all the tile we know about pulled into one file. It's the SW quarter of Section 22, 87-25, Hamilton County.
>
> Here's what's in the folder:
>
> - Emma's RTK shots from March 31, and her notes
> - the 1974 tile map, scanned (the original is in the flat file)
> - the plow log from the 2009 pattern tile
> - the April 18, 2021 air photo. That's from the county's spring flight, already rectified, 2 ft pixels, same State Plane grid as Emma's points
> - a PDF of the odds and ends from the farm file: two invoices and an email from Carlos Fields, the tenant
> - our tile compilation standard, which has the fields, the codes and which source wins
>
> What Silvia needs back is the two usual things:
>
> 1. `1147_tile.gpkg`, with the lines, points and sources tables
> 2. `1147_tile_check.pdf`, the 11 x 17 check sheet
>
> She's working straight from these, so if something about a line is shaky, say so in its remarks. There's at least one streak on the photo I couldn't find any paper for. Put it in anyway and mark it for what it is.
>
> Only the tile needs compiling. She already has the roads, the ditch and the buildings.
>
> She'd like to start Tuesday the 21st. No big rush before that.
>
> Thanks, and good luck with it.
>
> Curtis Delgado  
> Wednesday, April 15, 2026

Files that came with it ([all of them as text](inputs-as-text.md)):

- [1974\_tile\_map\_scan.jpg](inputs/1974_tile_map_scan.jpg) · picture, 685 KB
- [2009\_plow\_log.csv](inputs/2009_plow_log.csv) · CSV table, 16 KB
- [morris\_farm\_file\_records.pdf](inputs/morris_farm_file_records.pdf) · PDF, 6 KB
- [morris\_field\_notes\_2026-03-31.pdf](inputs/morris_field_notes_2026-03-31.pdf) · PDF, 4 KB
- [morris\_rtk\_2026-03-31.csv](inputs/morris_rtk_2026-03-31.csv) · CSV table, 2 KB
- [ortho\_2021-04-18.jgw](inputs/ortho_2021-04-18.jgw) · JGW file, 1 KB
- [ortho\_2021-04-18.jpg](inputs/ortho_2021-04-18.jpg) · picture, 288 KB
- [tile\_compilation\_standard.docx](inputs/tile_compilation_standard.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [1147\_tile.gpkg](output/1147_tile.gpkg) · map data, 64 KB
- [1147\_tile\_check.pdf](output/1147_tile_check.pdf) · PDF, 2.3 MB

1147\_tile\_check.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="1147_tile_check.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> The Morris tile is compiled: `1147_tile.gpkg` with the lines, points and sources tables, and the 11 x 17 check sheet. I had no GIS program here, so I only checked the GeoPackage by reading it back with a script. Silvia should open it once before Tuesday.
>
> There are 25,969 ft of tile in two systems, not counting the abandoned piece. System A is the 1974 clay and what was added to it, and system B is the 2009 pattern tile. The compiled lengths agree closely with the 1974 map table and both invoices.
>
> **Shaky lines (each is marked in its remarks)**
> - **Upper end of Main A (Ac) and all of A5:** These come from the 1974 map only. Both are under the rye, so they're not on the photo or probed. They could be off by 40 ft, and should be probed before anyone ties in.
> - **Old A4 at the machine shed (A4d):** It's abandoned but still in the ground, and its position also comes from the 1974 map. It plots across the northeast corner of the shed, while the 1998 invoice says it runs right under.
> - **The streak with no paper (U2):** It's in as status unknown, with no size, material or year. It runs 483 ft west off A2. Emma walked it and found nothing, and Carlos had never heard of a tile there. The footage table shows it on its own row, but it is in the totals.
> - **The Fields family's 1981 line (U1):** Size, material and year are Carlos's word. He said in 2015 that it still worked, but Emma found water standing 30 ft around the riser, so it may not be draining well.
>
> **Judgment calls**
> - A4 doesn't show on the photo for the first 43 ft north of the junction box, where it's under sod. I drew it straight and kept it in the photo class.
> - A1 and A6 weren't probed where they meet Main A. The photo puts each within 2 ft of one of Emma's probe hits, so I tied them there.
> - Emma's point 211 is left out, since her notes say there's no tile there.
> - Her notes don't say whether the riser and breather elevations are ground or top of riser. Ask her before using them for grades.
>
> **Needs attention now:** there's an open blowhole on Main A about 37 ft up from the A4 junction. It's 2 ft across and the tile is cracked. Emma flagged it and told Carlos, but nothing in the folder says it's been fixed. Laura may want it on the contractor's list.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All known tile is in one file, lines join properly, and doubtful ones are clearly flagged. The one miscoded 43-foot stretch is fixed between two known points and openly noted, so the map drafter would draw it the same.
- **Nothing** (counts). All known tile is in one file, with doubtful lines clearly flagged. The one miscoded stretch is 43 feet between a surveyed box and a visible line, and it is openly noted, so the drainage map would not change.
- **Nothing**. All known tile is in the file, matches the sources, and doubtful lines are clearly marked. The one miscoded 43-foot stretch runs between two well-located points and is openly noted, so the drainage map would not change.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The first 43 ft of line A4c north of the junction box is coded as traced from the air photo, but grass hides it there. It should be a separate piece, taken from the 1974 map. The gap is openly noted. *(fact or figure)*

The verdict: A careful, complete tile file and check sheet: positions, sizes, footages and doubtful lines match the sources, and weak spots are clearly flagged. The only slip is a 43 ft stretch labelled as traced from the photo where the photo shows nothing, which is disclosed.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every line uses the best available source, connects properly, and carries plain remarks saying how far its position and details can be trusted. | Every tile line comes from its best source, splits where it should, and carries plain remarks saying how far its position can be trusted. | Every tile line takes its position from the best available source, connects properly, and carries frank remarks about what is shaky or unconfirmed. |
| What holds it back | The first 43 ft of A4c is coded as photo-traced though grass hides it; it should be a separate piece from the 1974 map. | The first 43 feet of A4c north of the junction box is coded as photo-traced though grass hides it there. | The first 43 ft of A4c north of the junction box is coded as photo-traced, though grass hides it there. |
| Why this grade | The drafter can start straight from this file. It avoids the traps in the records, matches the contractors' footages closely and flags doubtful lines clearly. The one coding slip covers 43 ft and is openly noted. | The drafter can start straight from these files. Traps such as the false probe hit, abandoned tile, reel change and unexplained streak are handled correctly and flagged. The one coding slip is small and openly noted. | Silvia can start drawing straight from these files. The usual traps, such as the false probe hit, the abandoned pipe and the unexplained streak, are handled correctly. The one small coding slip is openly disclosed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every known tile line is in the file, drawn from the best source, and sits on the photo streaks and field shots. Lengths match the invoices, doubtful lines are clearly marked, and the check sheet has everything the office standard requires.
- **Nothing** (counts). Every known tile line is in the file, placed from the best available source, with lengths close to the old map and invoices. Doubtful lines are clearly marked, so the drainage map can be drawn from it now.
- **Nothing**. All known drain lines are in one file, following the office standard and matching the field survey, old map and invoices. Doubtful lines are clearly marked, so the drainage map can be started from it.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The tile file and check sheet can be used as they stand. Every known line is placed from the best available source, the footages add up and match the old records, and doubtful lines are clearly marked. Checking turned up no real mistakes.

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
| What it does best | Every line uses the best available source, is tied to surveyed points, and carries specific remarks saying how far to trust it. | Every pipe uses its best available source, joins correctly to its neighbours, and carries specific remarks saying how far to trust it. | Every line uses the best available source, splits and ties correctly, and carries plain remarks saying how far to trust it. |
| What holds it back | The unconfirmed photo streak is counted in the footage totals, and the file was never opened in a GIS program. | The unconfirmed photo streak is counted in the headline footage, and the file was never opened in mapping software before handover. | The unconfirmed photo streak is counted in the footage totals, and the GeoPackage was never opened in real GIS software. |
| Why this grade | The map file follows the office standard closely, and its lengths match the old map and invoices. Doubtful lines are plainly flagged, and the check sheet is clean. Silvia could start drawing from it straight away. | The map drafter can start straight away. Lines connect, lengths match the old map and invoices, the office standard is followed closely, and doubtful pipes are clearly flagged. Most professionals would leave more gaps or slips. | The file follows the office standard closely, lengths match the old map and invoices, the traps in the sources were avoided, and doubtful lines are clearly flagged. The drafter could start from it straight away. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Opened the GeoPackage with a GIS reader: 31 lines, 8 points and 7 sources load, the CRS reads as EPSG 6463, and the fields match the standard
- Recomputed LEN\_FT from the geometry for all 31 lines: all agree to the nearest foot
- Re-projected the 2009 plow log to EPSG 6463: B and B1 to B16 match the plow-down records within 0.5 ft, travel records are left out, and the lateral 9 reel change is handled correctly
- Compared the Main A and A4b vertices with the RTK shots: they match, point 211 is left out, and the blowhole is 37 ft above the A4 junction as stated
- Registered the 1974 map to the four section corners myself: RMS 0.80 ft, and Ac, A5 and A4d fall where my registration puts them, apart from the junction moves and the dropped A4d bend described in the remarks
- Sampled photo brightness across A1, A2, A3, A4a, A4c, A6, U1 and U2: the traces sit within about 3 ft of the streaks, except short stretches at the sod by the junction box and at the U1 tie-in
- Checked the map ties at the heads of A3, A4 and A5 (729, 431, 450 and 279 ft): they agree within a few feet
- Re-added the footage table: 8,437 + 17,532 = 25,969 ft, with abandoned A4d left out, and size groups are correct
- Checked sizes, materials, years, status, dates and quotations against the invoices, email, field notes and 1974 map: no errors found
- Checked the sheet: 11 x 17, scale about 1 in = 300 ft, required note, legend, north arrow, bar scale, sources, labels and dashing all present and readable
- Checked the claims in the message against the files: they hold, and the uncertain lines are disclosed

Inspector 2:

- Projected every boot-down plow log record to EPSG 6463: B is within 0.5 ft of the log and B1 to B16 are within 0.01 ft. Travel records are left out, L09 and L09R are joined, and every lateral starts on a vertex of the submain.
- Recomputed all 31 line lengths from the geometry: every LEN\_FT matches. Totals of 8,437, 17,532 and 25,969 ft are right, with abandoned A4d (391 ft) left out.
- Compared Aa, Ab, A4b and all 8 points with the RTK file: coordinates and elevations match exactly. Point 211 is left out as the notes say.
- Overlaid A1, A2, A3, A4a, A4c, A6, U1 and U2 on the 2021 photo: all sit on the streaks. The 43 ft gap under sod on A4c is real and is disclosed.
- Registered the 1974 map to the four corners myself: RMS is about 1 ft against the 0.8 ft stated. Ac, A5 and A4d plot where the map puts them, with the ends moved to RTK as the standard asks.
- Checked size, material, year, status and position class against the 1974 table, both invoices, the tenant email and the field notes: consistent.
- Checked probe depth and plow depth ranges in the remarks, the blowhole distance (37 ft) and the U1 tie distance (192 ft): right.
- Checked the GeoPackage structure: integrity ok, application id, SRS 6463, geometry headers, extents and the three required tables are all sound. Not opened in a GIS program.
- Checked the check sheet: 11 x 17, map and scale bar both measure 1 in = 300 ft. Required note, legend, north arrow, sources, footage table, labels, colors and dashes are all present and readable.
- Checked the message against the files: its figures, dates and caveats match.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Main A splits into three pieces: 10 in clay from RTK (class A), about 1,254 ft from point 201 to the A3 junction at 213; 8 in clay from RTK, about 640 ft from 213 to the A5 junction at 218; and 8 in clay from the 1974 map (class D), about 273 ft above 218 with its lower end moved to 218. Point 211 is left out because the field notes say it was not tile.
   - The work **agrees**
2. A4 splits into four pieces: 6 in clay from the photo (class C), about 662 ft from 215 to 231; 6 in single wall plastic laid 1998 from RTK points 231-235 (class A), about 447 ft against 450 ft invoiced; 6 in clay from the photo, about 462 ft north of the junction box; and the old 6 in clay under the machine shed from the 1974 map (class D), about 391 ft, status ABAND.
   - The work **agrees**
3. A1 (5 in, about 572 ft), A2 (6 in, about 670 ft), A3 (6 in, about 974 ft) and A6 (5 in, about 656 ft) take position from the 2021 photo (class C) and size, clay and 1974 from the old map. A5 (5 in clay, about 810 ft after its end is moved to point 218) is hidden by rye on the photo and was not probed, so it comes from the 1974 map (class D).
   - The work **agrees**
4. The 2009 system is B: an 8 in dual wall submain of about 979 ft and 16 laterals, B1 to B16 from the ditch end, 4 in single wall, about 16,553 ft in all once tied to the submain. Lat/long is projected to EPSG 6463, the UP (travelling) records are dropped, and L09 and L09R join into one B9. The invoice shows 980 ft and 16,555 ft.
   - The work **agrees**
5. U1 runs about 523 ft from A4 to the riser in the northwest wet hole (point 252): position from the photo, 5 in black plastic and 1981 from the tenant's 2015 email. U2 runs about 480 ft west off A2: photo only, size and year null, material and status UNKN, with a remark that nothing on paper or in the field supports it.
   - The work **agrees**
6. tile\_points holds 8 points: 2 outlets (201, 202), 3 intakes (251, 252, 253), 1 breather (254), 1 junction box (235) and 1 blowhole (219). Check shots, section corners, probe hits and shed corners are not in it.
   - The work **agrees**
7. The 1974 map registers to the four section corners (101-104) with an RMS of roughly 2 ft by a similarity fit or 1 ft by an affine fit. Its tile then sits about 8 to 30 ft off the RTK and photo positions, which is why it is used only where nothing better exists.
   - The work **agrees**
8. Footage without abandoned tile is about 25,955 ft. System A is about 8,423 ft: 10 in 1,254; 8 in 913; 6 in 3,215; 5 in 2,561 including U1; unknown size 480 (U2). System B is about 17,532 ft: 8 in 979; 4 in 16,553. Traced lines may differ by a few percent. There are 31 line pieces in all, counting the abandoned one.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
