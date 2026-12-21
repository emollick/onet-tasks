# Optimize the distribution center cabling plan

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › everyday assignment for O\*NET task 18986

> **O\*NET task:** Use network computer-aided design (CAD) software packages to optimize network designs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Revise a distribution center's telecom floor plan to use the fewest wiring closets and least cable, size the cable tray, and update the cable schedule. |
|:---|:---|
| Employer (invented) | Lanvale Technology Design, Inc., Baltimore, MD |
| To hand over | Revised DXF drawing, full-size PDF plot and Excel cable schedule |
| Time a person needs from scratch | **21 hours** (three estimates: 18, 21, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Bonnie Kelly, RCDD, Principal, Lanvale Technology Design, Inc.  
> **To:** Tunde Smith, Network Designer  
> **Date:** Tuesday, March 10, 2026  
> **Subject:** 26-014 Holabird Avenue DC: optimize T-101 for the 75% CD issue
>
> Mr. Smith,
>
> Please optimize the cabling layout on T-101 for the Colgate Creek distribution center and bring the sheet to 75% CD. Mr. Romero's 50% layout works, but it uses three IDFs, and its tray is a 24-inch placeholder throughout. Mr. Watkins has now answered our questions on the spaces, and his email is in the folder.
>
> The aim is the fewest IDFs that keep every drop within our length limit and, after that, the least horizontal cable. You may use any of the six candidate spaces. The MDF, the device locations and the tray routes R01 to R20 stay where they are. Once the rooms are settled, reassign the drops and size the tray to TDS-04.
>
> Please send me by Friday noon:
>
> 1. The revised drawing, T-101_75CD.dxf, worked up from the 50% file, with the device tags, racks, tray, backbone, sheet schedules, notes and title block all brought up to date.
> 2. A full-size PDF plot of the sheet.
> 3. The updated cable schedule workbook, Cable_Schedule_75CD.xlsx. Please add one tab listing the room combinations you tested, with the longest drop and total cable for each, and a comparison of the 50% and 75% layouts. I expect Mr. Watkins to ask why we chose the rooms we did.
>
> Please date the issue March 16, 2026. I will check the set on Friday afternoon, and it goes to Mr. Watkins on Monday.
>
> Thank you,
>
> Bonnie Kelly
>
> Attachments: T-101_50CD.dxf, T-101_50CD.pdf, Cable_Schedule_50CD.xlsx, TDS-04_Cabling_and_Pathway_Standard.pdf, RE_26-014_telecom_spaces.eml

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cable\_Schedule\_50CD.xlsx](inputs/Cable_Schedule_50CD.xlsx) · Excel workbook, 29 KB
- [RE\_26-014\_telecom\_spaces.eml](inputs/RE_26-014_telecom_spaces.eml) · email, 2 KB
- [T-101\_50CD.dxf](inputs/T-101_50CD.dxf) · CAD drawing (DXF), 504 KB
- [T-101\_50CD.pdf](inputs/T-101_50CD.pdf) · PDF, 800 KB
- [TDS-04\_Cabling\_and\_Pathway\_Standard.pdf](inputs/TDS-04_Cabling_and_Pathway_Standard.pdf) · PDF, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Cable\_Schedule\_75CD.xlsx](output/Cable_Schedule_75CD.xlsx) · Excel workbook, 35 KB
- [T-101\_75CD.dxf](output/T-101_75CD.dxf) · CAD drawing (DXF), 502 KB
- [T-101\_75CD.pdf](output/T-101_75CD.pdf) · PDF, 1.0 MB

T-101\_75CD.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="T-101_75CD.dxf, page 1" width="420"></a>

T-101\_75CD.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="T-101_75CD.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Ms. Kelly,
>
> T-101 is at 75% CD with two IDFs instead of three. **IDF-1 is in Space C**, west of the cooler, and **IDF-2 is in Space E**, the corner of Maintenance 123. Every drop is within 285 ft.
>
> **Why C and E**
> - **One IDF is not enough.** Space F comes closest, but three outlets in Shipping 121 (D069, D071 and D072) would run 288 to 307 ft.
> - **Only three of the 15 pairs keep every drop within the limit.** C + E uses the least cable:
>
> | Pair | Longest drop, ft | Horizontal cable, ft |
> |---|---|---|
> | C + E | 283 | 49,379 |
> | A + F | 284 | 50,211 |
> | C + F | 283 | 50,519 |
>
> - **Dropping Space D and keeping A and F also works.** It takes 832 ft more cable than C + E. Mr. Watkins may ask about this one.
>
> **50% and 75% compared**
>
> | | 50% CD | 75% CD |
> |---|---|---|
> | IDFs | 3 | 2 |
> | Longest drop, ft | 284 | 283 |
> | Horizontal cable, ft | 48,159 | 49,379 |
> | Fiber backbone, ft | 1,166 | 851 |
> | 24-inch tray, ft | 1,808 | 14 |
>
> Horizontal cable rises by 1,220 ft. Against that, the owner saves about \$21,000 by his own allowance for one IDF.
>
> **Tray:** R05 is 18 x 2 and the MDF stub stays 24 x 2. R02, R03, R10, R18 and S-1 are 8 x 2, and everything else is 6 x 2. All twenty runs still carry cable, so none came off the sheet.
>
> **Please look at these on Friday**
> 1. **X006**, the door controller west of Shipping 121, is the longest drop at 283 ft from the MDF. That leaves 2 ft, so any field reroute could put it over.
> 2. **Stub S-1** is at 29.6% fill. One more Cat 6A cable into IDF-1 would push it to 12 x 2.
> 3. **IDF numbers have changed.** IDF-1 was Space A at 50% and is now Space C. Note 8 on the sheet says so.
> 4. **Riser sizes** are my addition to the plan and Note 2: 6 x 2 at R04/R06 and 18 x 2 at R05/R10.
> 5. **The title block** reads TS / BK, following the 50% format. Your check is still to come.
>
> My length calculation reproduced all 178 lengths in the 50% schedule before I used it on the new layout. The drawing, its schedules and the workbook agree on rooms, counts, sizes and lengths. The architectural background and device locations are unchanged. I plotted the PDF from the DXF but have not opened the DXF in AutoCAD, so please open it there before Monday.
>
> The room combinations and the comparison are on the new Room Options tab.
>
> Files are in output/:
> - T-101_75CD.dxf
> - T-101_75CD.pdf
> - Cable_Schedule_75CD.xlsx
>
> Tunde Smith

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The two equipment rooms chosen are right, every cable is within the limit, and drawing and workbook agree. The unlisted three-room tests do not matter, because two rooms are enough and all one- and two-room options are shown.
- **Nothing** (counts). The drawing and workbook agree, every cable is within the limit, and the room choice is clearly justified. The unlisted three-room options cannot change the choice, because two rooms already work and fewest rooms wins.
- **Nothing**. The drawing, plot and workbook agree, every cable is within the limit, and the room choice is clearly justified. The unlisted three-room options were already ruled out, because two rooms are enough and fewest was the aim.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The room options tab says all 20 three-room combinations were tested but does not list them. The request asked for the longest drop and total cable for each one tested; only the cable saving of the best is given. The room choice is unaffected. *(missing)*

The verdict: The design is right: two equipment rooms instead of three, every cable run within the limit, the least cable of any workable pair, and drawing and workbook that agree. The only gap is that the three-room combinations tested are mentioned but not listed.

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
| What it does best | It finds the right two-room layout, proves it against every one- and two-room option, and keeps drawing, schedules and workbook in agreement. | It finds the correct two-room layout and carries it consistently through the drawing, device tags, tray sizes, schedules and workbook. | It finds the right two-room layout, proves it against every one- and two-room option, and carries it consistently through drawing, schedules and workbook. |
| What holds it back | The 20 three-room combinations are said to be tested but are not listed with their longest drop and cable total. | The options tab says all 20 three-room sets were run but does not list their longest drops and cable totals. | The 20 three-room combinations are said to be tested but are not listed with longest drop and total cable, as the request asked. |
| Why this grade | The room choice, cable lengths and tray sizes are right and follow the office standard. The sheet is ready to issue, and the options tab answers the architect's likely question. Most professionals would slip somewhere in this much detail. | It cuts three equipment rooms to two, proves that choice against every one- and two-room alternative, and sizes the cable tray correctly. Drawing and workbook agree throughout. Most professionals would slip somewhere in this much detail. | It cuts three equipment rooms to two, keeps every cable within the limit, sizes the tray correctly and explains the choice clearly. Most professionals would slip somewhere in so many linked figures; only a minor listing is missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every cable length and room combination, and they match. Two closets is the minimum and C plus E uses least cable. Drawing and schedules agree. The unlisted three-closet options were already ruled out.
- **Nothing** (counts). An independent recalculation matched every cable length and confirmed the two chosen rooms. Drawing, schedules and workbook agree. The unlisted three-room options cost more, and the best one is already mentioned, so nothing changes.
- **Nothing**. The two closets chosen are right, every cable is within the limit, and drawing, plot and workbook agree. The unlisted three-closet results change nothing, because two closets already work and the best three-closet result is stated.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Room Options tab says 20 three-closet combinations were also tested but lists none of them. The request wanted longest drop and total cable for every combination tested. The choice of rooms is unaffected, since two closets already meet the limit. *(missing)*

The verdict: The work picks the right two equipment rooms, and its cable lengths, tray sizes, drawing and workbook all check out and agree. The only gap is that the three-room combinations it says it tested are not listed, which does not change the choice.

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
| What it does best | It proves two closets, Spaces C and E, are the right choice, and the drawing, schedules and workbook all agree. | It tests every one- and two-closet option, picks the right pair, and carries that choice consistently through drawing, schedules and workbook. | It finds the right two closets, proves the choice against every one- and two-closet option, and keeps drawing, schedules and workbook in agreement. |
| What holds it back | The options tab mentions 20 three-closet combinations but does not list their longest drops and cable totals. | The options tab says twenty three-closet combinations were run but gives figures only for the best one. | The twenty three-closet combinations it says were tested are not listed with their longest drop and cable total, as the request asked. |
| Why this grade | The closet choice is correct and explained for the architect. Every device, tray size and schedule was updated consistently, and tight spots are flagged for checking. Most professionals would leave some mismatch in a job this detailed. | It finds the cheapest layout that meets the length limit, sizes the cable tray to the office standard, and explains the choice clearly. Drawing and workbook agree, and the only gap found is harmless. | The room choice, cable assignments and tray sizes follow the office standard, and the drawing and workbook agree. The cover note flags the tight spots to check. The only gap is an unlisted set of options that changes nothing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the TDS-04 length model from the DXF coordinates: it matches all 178 lengths, exit runs and serving rooms in both the 50% and 75% schedules.
- Ran every set of 0, 1, 2 and 3 IDFs: C + E is the cheapest pair that meets the limit (283 ft longest, 49,379 ft). A + F is 50,211 ft and C + F is 50,519 ft. All 22 rows on the Room Options tab match.
- Confirmed no single IDF works. Space F leaves D069, D071 and D072 at 288 to 307 ft.
- Recomputed the cable load on every run, stub and riser with the 2.4 tie rule: all loads, fills and sizes match the Tray Runs tab, the tags, the polyline widths and the sheet schedule.
- Backbone lengths of 333 ft and 518 ft recalculated and correct. The drawn routes match the runs listed.
- Device blocks in the DXF: positions and attributes are unchanged from 50% except the serving room, which agrees with the workbook for all 178.
- The A- and S- layers are identical to the 50% file. The DXF audit shows no errors.
- Title block, date, revision lines, notes, room schedule and tray schedule are updated and agree with each other.
- The PDF is 42 x 30 in. At high zoom the plan areas checked are legible and match the DXF.
- 50% to 75% comparison figures recalculated and correct, including 81 drops moved, tray footage by size and the \$21,000 saving.

Inspector 2:

- Rebuilt the TDS-04 length model from DXF coordinates: it reproduced all 178 lengths in the 50% schedule and all 178 in the 75% schedule, component by component, with no differences.
- Ran the MDF alone, all 6 single IDFs, all 15 pairs and all 20 triples: longest drop, count over 285 ft and total cable match the Room Options tab. Only A+F, C+E and C+F pass, and C+E is least at 49,379 ft.
- Checked that each drop is assigned to its shortest room: all 178 are correct. MDF/IDF-1/IDF-2 drops are 105/40/33 and cables 188/68/48, and 81 drops moved, as stated.
- Recomputed the heaviest-point load on all 20 runs, 3 stubs and 2 risers using the 2.4 tie rule, backbone included: every load, cable count, location, fill and tray size matches.
- Recomputed the backbone: 333 ft and 518 ft, total 851 ft, with the routes as listed.
- Compared the 50% and 75% DXF files: the architectural and structural entities, device positions and all device attributes except TR are identical. The DXF audit shows no errors.
- Cross-checked DXF device tags, tray tags, polyline widths, racks, stubs, room and tray schedules, notes, revisions and title block against the workbook: all agree.
- Viewed the PDF at 300 dpi: one ARCH E1 page (42 x 30 in.), legible, with all plan tags, notes and schedules matching the DXF.
- Checked the 50% vs 75% comparison, the \$21,000 saving, the S-1 threshold (4.738 + 0.071 exceeds 4.8 sq in) and the X006 statement in the message: all correct.
- Checked deliverables against the brief and TDS-04 section 6: three files correctly named, original tabs kept, the options and comparison tab added, dated 03/16/2026.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Two IDFs are needed. With the MDF alone the longest drop is 577 ft, and every single-space option leaves drops over 285 ft (best is Space F: 3 drops over, longest 307 ft).
   - The work **agrees**
2. The best pair is Spaces C and E, numbered west to east as IDF-1 (C) and IDF-2 (E): all 178 drops pass, longest 283 ft (X006, from the MDF), total horizontal cable 49,379 ft.
   - The work **agrees**
3. Only two other pairs pass: A+F (longest 284 ft, 50,211 ft of cable) and C+F (longest 283 ft, 50,519 ft). Simply deleting the 50% layout's IDF at Space D gives A+F, which passes but uses 832 ft more cable than C+E.
   - The work **agrees**
4. Assignments for C+E: MDF 105 drops / 188 cables / 29,691 ft (longest 283 ft); IDF-1 40 drops / 68 cables / 11,692 ft (longest 271 ft); IDF-2 33 drops / 48 cables / 7,996 ft (longest 278 ft). Totals 178 drops, 304 cables.
   - The work **agrees**
5. Tray sizes at 30% fill: S-MDF 24x2 (13.22 sq in); R05 18x2 (9.05); R02 (4.54), R03 (3.76), R10 (3.96), R18 (3.80) and S-1 (4.74) 8x2; all other runs and S-2 (3.24) 6x2. All of R01 to R20 carry cable, so none comes off; the old stubs at A, D and F come off. Riser R05/R10 is 18x2, riser R04/R06 is 6x2.
   - The work **agrees**
6. New stubs: S-1 runs 9 ft from the Space C rack point (331, 110) east to R18; S-2 runs 15 ft from the Space E rack point (479, 35) north to R09. Both at 20 ft AFF.
   - The work **agrees**
7. Backbone: MDF to IDF-1 333 ft (S-MDF, R05, R10, R11, R18, S-1); MDF to IDF-2 518 ft (S-MDF, R05, R10, R11, R12, R19, R09, S-2, by the late-turn rule).
   - The work **agrees**
8. Comparison: 50% layout has 3 IDFs (A, D, F), 48,159 ft, longest 284 ft; 75% layout has 2 IDFs, 49,379 ft, longest 283 ft. One fewer IDF (about \$21,000) for 1,220 ft more horizontal cable.
   - The work **agrees**

</details>

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/18986-optimize-the-distribution-center-cabling/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/18986-optimize-a-freight-dock-cabling-layout/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
