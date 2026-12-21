# Update a pipeline corridor's structure inventory from photos

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21728

> **O\*NET task:** Interpret aerial or ortho photographs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Interpret new aerial photos of a gas pipeline corridor, update the list of nearby buildings and dwelling units, and mark up the photo. |
|:---|:---|
| Employer (invented) | Salish Basin Natural Gas, Seattle, WA |
| To hand over | Excel structure inventory and marked-up photo PDF |
| Time a person needs from scratch | **8 hours** (three estimates: 7, 8, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Hey,
>
> L-1240 segment 14 is yours now. I'm off to the Tacoma mapping project on Monday, and this is the one thing I didn't get to.
>
> It's the usual structure update. We flew the corridor in April with the leaves off, and the structure list still shows what Priya saw in July 2023. Go through the new photo inside the 660 ft band, both sides of the pipe, and bring her list up to date: what's still there, what's gone, what's new, and anything she had wrong or couldn't see. Follow PG-07 for the codes, the counting and the numbering. If something's hard to call, make the call and say why in the remarks.
>
> Two things to hand over:
>
> 1. The updated workbook, `L1240_structures_2026.xlsx`. Keep Priya's layout and fill in all three sheets (Structures, ROW items, Tally).
> 2. The marked-up photo, `L1240_markup_2026.pdf`, done the way PG-07 section 8 says.
>
> Both go to Jordan Berry in Pipeline Integrity. Jordan runs the class location study straight off your unit counts, so you don't need to work out the class yourself. Wayne Gutierrez in Right-of-Way will look at the ROW sheet for anything new sitting on the easement.
>
> Everything's in the folder:
>
> - two ortho tiles, west and east, with their world files
> - the centerline points with stationing
> - Priya's 2023 workbook
> - PG-07
> - the delivery note from the flight
>
> The 2023 photo isn't in there. Her list has coordinates and sizes for everything, and that's all you need to compare against.
>
> It'd be good to get it to Jordan by Friday, November 20.
>
> Thanks for picking this up. There's a half-decent coffee maker behind the plotter, also yours now.
>
> Emma Burns  
> Pipeline GIS, Salish Basin Natural Gas, Seattle  
> emma.burns@salishbasingas.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [L1240\_centerline.csv](inputs/L1240_centerline.csv) · CSV table, 1 KB
- [L1240\_ortho\_2026-04\_east.jgw](inputs/L1240_ortho_2026-04_east.jgw) · JGW file, 1 KB
- [L1240\_ortho\_2026-04\_east.jpg](inputs/L1240_ortho_2026-04_east.jpg) · picture, 934 KB
- [L1240\_ortho\_2026-04\_west.jgw](inputs/L1240_ortho_2026-04_west.jgw) · JGW file, 1 KB
- [L1240\_ortho\_2026-04\_west.jpg](inputs/L1240_ortho_2026-04_west.jpg) · picture, 829 KB
- [L1240\_structures\_2023.xlsx](inputs/L1240_structures_2023.xlsx) · Excel workbook, 15 KB
- [PG-07\_structure\_interpretation.pdf](inputs/PG-07_structure_interpretation.pdf) · PDF, 6 KB
- [flight\_notes.txt](inputs/flight_notes.txt) · text, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [L1240\_markup\_2026.pdf](output/L1240_markup_2026.pdf) · PDF, 3.2 MB
- [L1240\_structures\_2026.xlsx](output/L1240_structures_2026.xlsx) · Excel workbook, 18 KB

L1240\_markup\_2026.pdf (the first 2 of 3 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="L1240_markup_2026.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="L1240_markup_2026.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Emma,
>
> The updated workbook and the marked-up photo for L-1240 segment 14 are done. Counted units go from 37 in 2023 to 54 now.
>
> | | Records | What |
> |---|---|---|
> | New | 17 | 055 to 071 |
> | Changed | 2 | 007, 015 |
> | Removed | 4 | 017, 039, 044, 045 |
> | No change | 48 | |
>
> **For Jordan**
> - **Subdivision east of the second county road:** it has six finished houses, one framed house and two foundations. All nine count as 1 unit each under PG-07. It replaced the farmhouse (044) and barn (045).
> - **Townhouses:** there are two new buildings, 069 with 4 units and 070 with 3. I counted units from the roof party walls, drives and yards.
> - **007:** Priya's "assumed shed" under the maples is a house, so it is now DW with 1 unit.
> - **058:** this is a ballfield 75 ft from the centerline, and it wasn't on the 2023 list. The photo can't show whether it was built since or missed. The church (042) is still there at 224 ft.
>
> **For Wayne: three new items in the right-of-way**
> - **R-06:** a spoil pile about 135 ft long lies across the centerline at 458+66 to 459+99. I'd get this one to him first.
> - **R-07:** a dirt haul road crosses at the east end of that pile.
> - **R-05:** a 20x12 shed (056) stands 13 ft from the centerline at 433+06 to 433+26.
>
> **Judgment calls**
> - **Drive-bys:** 055, a cottage behind 021, is coded DW at medium confidence. 043, the "Parsonage?", stays DW. Both count as 1 unit and are marked for a field check, as is the shed (056).
> - **SFR rows:** they are now DW, but I left their status alone because only the code changed.
> - **Creek and gravel drive (R-02, R-04):** they measured up to about 16 ft off the 2023 stations, so I updated them. The old values are in the descriptions.
> - **Tally:** the 2026 record count (67) leaves out the four removed structures.
>
> **Before it goes out:** the Interpreter name in row 2 of the Structures sheet is blank and needs filling in. I haven't sent anything to Jordan or Wayne.
>
> The marked-up photo is three sheets at 1 in = 150 ft on 11 x 17.
>
> Files are in output/:
> - L1240_structures_2026.xlsx
> - L1240_markup_2026.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 1 minute | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 minute**. The building counts, the codes, the right-of-way items and the marked-up photo hold up against the new photo and the company's rules. Only the name of the responsible photo reader is missing from the record.
  - Fill in the blank at the top of the structure list with the name of the person who takes responsibility for reading the photo. (1 minute)
- **1 minute** (counts). The building list, unit counts, right-of-way items and marked-up photo are sound and follow the company's rules. Only the photo reader's name is missing. One slightly misplaced remark about an RV pad changes nothing.
  - Fill in the name of the person who read the photo, left as a blank line at the top of the structure list. (1 minute)
- **1 minute**. The building counts, codes, easement items and marked-up photo hold up against the new photo and the company's rules. Only the interpreter's name is missing. One slightly wrong remark about a neighbouring RV changes nothing.
  - Type the name of the person responsible for reading the photo into the blank line at the top of the structure list. (1 minute)

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The header of the structure list leaves the interpreter's name as a blank line. The 2023 list names the person who read the photo, so someone must fill this in before it is filed. *(missing)*
2. The note on new manufactured home 059 says an empty pad and an RV pad both lie beyond it. Only the empty pad does; the RV pad is directly across the park street. No count changes. *(fact or figure)*

The verdict: The update is reliable: it finds every new, removed and changed building, counts 54 units correctly, and flags the shed, dirt pile and haul road on the pipeline easement. The only faults are a blank interpreter name and one loosely worded location note.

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
| What it does best | Every hard call, from the hidden house to the backyard cottage, foundations and townhouse units, is right and explained, so the 54-unit count can be trusted. | Every hard call is right and explained, including the hidden house, backyard cottage, unfinished houses and townhouse units, so the 54-unit count can be relied on. | It gets the unit count right, including the hidden house, backyard cottage, homes under construction and townhouses, and explains each call in the remarks. |
| What holds it back | The interpreter's name is left blank in the header, and one remark misplaces an RV pad. | The interpreter's name is left blank in the header, and one remark slightly misplaces an RV pad. | The interpreter's name is left blank in the header, and one remark misplaces an RV pad. |
| Why this grade | The building list, easement items and unit totals follow the office's rules and match the photo, including traps many people would miss. The maps are clear and print-ready. Only a blank name and one loose remark need fixing. | The unit count that drives the safety study is right, new items on the easement are measured and described, and the map sheets are easy to read. Most professionals would miss or miscode something here. | Jordan can use the unit counts as they stand. The hard calls follow the procedure, new easement items are described for Wayne, and the maps are clean and readable. Most professionals would miss or miscode something here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Checked against the new photo, the list catches every new, missing and changed building, the home counts add up, and the hard calls are explained. The marked-up map is clear. Only a name blank remains, already pointed out.
- **Nothing** (counts). The building list, unit counts, easement items and marked-up photo agree with the new aerial photo and the company's rules. Hard calls are explained. Only the interpreter's name is blank, which is filled in at sign-off.
- **Nothing**. The list matches the new photo, the housing counts follow the company's rules, and the totals add up. Hard calls are explained and the maps are readable. Only the interpreter's name is blank, and the message says so.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The updated list and marked-up photo match the April 2026 photo: 54 counted homes and other units, with every new, changed and removed building logged by the rules. New items on the pipeline easement are caught, and no real mistakes were found.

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
| What it does best | It finds every structure change, counts units by the company's rules, and explains each hard call so the safety study can rely on it. | It catches and correctly codes the hard cases, such as the hidden house, backyard cottage, foundations and townhouse units, with reasons in the remarks. | Every structure change in the corridor is found, coded and counted by the house rules, with clear reasons given for the hard calls. |
| What holds it back | The interpreter's name is left blank, and some map labels, such as the PI-31 station text, overlap and are hard to read. | The interpreter name is left blank, and some remarks and right-of-way descriptions run longer than needed. | The interpreter name is left blank, and the less certain calls still need someone to drive by before they are settled. |
| Why this grade | The list, the tally and the marked photo agree, and the easy-to-miss items were caught: the hidden house, backyard cottage, unfinished homes, ballfield and dirt pile over the pipe. Only small finishing touches remain. | The unit count the safety study depends on holds up, the office rules are followed closely, the maps read clearly, and the message flags the dirt pile over the pipeline. Most professionals would slip somewhere. | The unit count that drives the safety study holds up, including easily missed items such as a hidden house, a backyard cottage and unfinished homes. The maps are readable, and the pipeline easement problems are clearly flagged. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed station, side and offset for all 71 records from the centerline points: stations agree within 1 ft, sides are correct, and the offsets I worked through for the new and changed records agree within about 2 ft.
- Overlaid the listed size and centre of every sized record on the ortho tiles: footprints match. 015 grew from 60x40 to 110x40 (+83%), and 007 is clearly a house.
- Checked the four removals (017, 039, 044, 045) on the photo: rubble, bare pad, new street and graded soil. All are gone; UNITS is 0 and LAST\_FLT is kept at 2023-07, as PG-07 requires.
- Searched the 660 ft band, including the forest edges, for missed structures: none found. The small sheds are about 10x8 ft (under 120 sq ft), and the RVs, containers, canopy and empty pads are correctly left out.
- Checked the buildings near the 660 ft limit (two to the north, two to the south): all lie wholly outside, so they are rightly not logged. 071, at 601 ft, is inside.
- Counted townhouse units from party walls, chimneys, drives and yards: 4 and 3. The subdivision has six finished houses, one framed and two foundations, for 9 units.
- Recounted the tally independently: DW 31, MH 12, MF 9, CM 1, AS 1, total 54 units and 67 live records. The formulas cover the full range and give the same values.
- Compared every row with the 2023 workbook: SFR recoded to DW, old N reset to E, and no unexplained changes. New IDs 055 to 071 run in station order.
- Straightened the right-of-way strip and measured it: R-01 to R-07 stations match the photo, and no other built, dumped or crossing item lies within 25 ft of the centerline.
- Measured the ballfield fence at 75 ft from the centerline; its 7 parked cars, the OA code, the 0 units and the distance remark are all correct.
- Checked the markup PDF: three 11x17 sheets at a true 1 in = 150 ft, all 71 records and 7 ROW items labelled, status colours match the workbook, and labels are readable.
- Checked the message's counts and claims against the files: they agree, and the blank Interpreter name is openly flagged.

Inspector 2:

- Mosaicked both ortho tiles from their world files, overlaid the centerline, 25 ft and 660 ft lines, and searched the whole band: every loggable structure is in the list, and none is missing or extra.
- Buildings left out (far-south houses, the north shop near 432+50, the north house near 464+00) all fall wholly outside 660 ft. Small yard sheds scale at under 120 sq ft.
- Recomputed station and side for all 71 records from the centerline points: all stations agree within 1 ft and all sides are right.
- Measured offsets on the photo for the new and changed records and a sample of the old ones: they agree within about 2 ft.
- Compared the 2023 and 2026 rows cell by cell: SFR recoded to DW, old N reset to E, removed rows carry R, 0 units and LAST\_FLT 2023-07, and IDs 055 to 071 run in station order.
- Checked the removed sites (017, 039, 044, 045), the changed ones (007 is a house, 015 is now 110x40), and the 4-unit and 3-unit townhouses on the photo: all confirmed.
- Recounted the Tally: formulas cover every row, 67 records and 54 units in 2026 against 54 and 37 in 2023.
- Measured the ROW items: road, creek, drive, shed, spoil pile and haul road stations all match the photo, and I found nothing else inside the 50 ft strip.
- Markup PDF: three 11x17 sheets at 1 in = 150 ft, with stationing, 660 ft limits, and every record labelled and coloured by status. Labels are readable.
- Message: its counts, distances, stations and stated judgment calls match the files. The blank Interpreter name is disclosed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Counted units in the 660 ft band rise from 37 (2023) to 54 (2026). 37 - 3 removed units (017, 039, 044) + 1 (007 reclassified as a dwelling) + 19 new (1 replacement house, 1 backyard cottage, 1 manufactured home, 9 plat houses, 7 townhouse units) = 54.
   - The work **agrees**
2. 2026 standing records by type (records/units): DW 31/31, MH 12/12, MF 3/9, CM 1/1, AS 1/1, OA 1/0, AG 6/0, OB 12/0; 67 standing records plus 4 kept with status R and 0 units = 71 rows.
   - The work **agrees**
3. Removed (R): 017 house (bare demolition scar, its garage 018 still stands), 039 manufactured home (empty pad), 044 farmhouse (now the plat street) and 045 barn (graded ground).
   - The work **agrees**
4. Changed (C): 007 was OB, low confidence, under maples; leaf-off it is a house about 52x30 with drive, cars, deck and chimney, so DW, 1 unit. 015 hay barn has grown from 60x40 to about 110x40 with a light-roofed addition on its east end.
   - The work **agrees**
5. New (N), 17 records, IDs 055 to 071 in station order (approx. station, side, offset to nearest wall): cottage 427+37 R 153; shed 433+16 L 12; house 436+65 L 274; ballfield 449+34 R 77; manufactured home 449+93 L 415; nine plat houses 455+40 to 460+24 L, offsets about 290-300 (south row, 4) and 422-429 (north row, 5); townhouses 461+02 R 293 (4 units) and 462+32 R 297 (3 units); shop 467+73 R 601. Plat houses almost level in station may be numbered either way round. The cottage behind 021 is a judgment call (own drive, parking, walk, deck, skylights): PG-07 says count it as DW with CONF M or L and FLD\_CHK Y.
   - The work **agrees**
6. Plat: 6 finished, 1 framed, 2 foundations, all counted under PG-07 section 4; the last graded lot on the south side has no foundation and is not logged. UC stage goes in remarks on three records.
   - The work **agrees**
7. The new ballfield's outfield edge is about 77 ft right of the centerline, inside the 300 ft limit, so it is logged OA, 0 units, with the distance in remarks. The church (042) at 224 ft keeps its distance note.
   - The work **agrees**
8. New ROW items: shed about 20x12 at 433+05 to 433+25 L, about 12 ft off centerline; soil stockpile and disturbed ground about 458+50 to 460+15, both sides; dirt haul road crossing about 459+70 to 459+91. The four old items (two county roads, the creek, one private drive) remain.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
