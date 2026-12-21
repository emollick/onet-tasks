# Optimize the distribution center cabling plan

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 18986 of [Computer Network Architects](../../../jobs/15-computing-and-math/15-1241.00-computer-network-architects/README.md)

> **O\*NET task:** Use network computer-aided design (CAD) software packages to optimize network designs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/15-computing-and-math/15-1241.00-computer-network-architects/18986-everyday-optimize-the-distribution-center-cabling/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Revise a distribution center's telecom floor plan to use the fewest wiring closets and least cable, size the cable tray, and update the cable schedule. |
|:---|:---|
| Employer (invented) | Lanvale Technology Design, Inc., Baltimore, MD |
| To hand over | Revised DXF drawing, full-size PDF plot and Excel cable schedule |
| Time a person needs from scratch | **21 hours** (three estimates: 18, 21, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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

- [Cable\_Schedule\_75CD.xlsx](output/Cable_Schedule_75CD.xlsx) · Excel workbook, 36 KB
- [T-101\_75CD.dxf](output/T-101_75CD.dxf) · CAD drawing (DXF), 502 KB
- [T-101\_75CD.pdf](output/T-101_75CD.pdf) · PDF, 855 KB

T-101\_75CD.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="T-101_75CD.dxf, page 1" width="420"></a>

T-101\_75CD.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="T-101_75CD.pdf, page 1" width="420"></a>

Covering note. The graders did not see it.

> Ms. Kelly,
>
> The 75% set for T-101 is ready for your Friday check. The layout drops from three IDFs to two, in Spaces C and E, and every drop is within the 285 ft limit.
>
> **Why Spaces C and E**
> - **One IDF does not work.** The closest is Space F, which leaves three drops at Shipping 121 over the limit, the longest at 307 ft.
> - **Three of the 15 pairs work.** C + E uses the least cable: 832 ft less than A + F, and 1,140 ft less than C + F.
> - **A third IDF is hard to justify.** It would save at most 2,622 ft of cable, against Mr. Whitfield's allowance of about \$21,000 per room.
>
> | | 50% CD | 75% CD |
> |---|---|---|
> | IDFs | 3 (Spaces A, D, F) | 2 (Spaces C, E) |
> | Horizontal cable | 48,159 ft | 49,379 ft |
> | Longest drop | 284 ft | 283 ft |
> | Fiber backbone | 1,166 ft | 851 ft |
> | 24 x 2 tray | 1,808 ft | 14 ft |
>
> IDF-1 is in Space C and IDF-2 is in Space E. All 20 numbered runs still carry cable, so none come off the sheet. Most of the tray is now 6 x 2, and only the MDF stub stays at 24 x 2. The new Room Options tab lists all 42 combinations of up to three IDFs, along with the 50% and 75% comparison.
>
> **Points to check**
> 1. **Longest drop:** X006, the door controller beside Shipping, is 283 ft from the MDF. That is 2 ft under our limit, so it should not move. The next longest drops are 278 ft.
> 2. **MDF stub:** it is 27.5% full, in the largest tray size in TDS-04.
> 3. **Switch ports:** IDF-1 takes 68 cables and IDF-2 takes 48. If every cable is patched, IDF-1 needs more than one 48-port switch and IDF-2 fills one. I do not know what switch the \$21,000 assumes, so please confirm it with Mr. Whitfield.
> 4. **Unused spaces:** I kept Spaces A, B, D and F marked on the plan, with a note that they return to storage.
> 5. **Title block:** it reads TS / BK. Your initials carry over from the 50% sheet, pending your check.
>
> I also moved a few tags to clear the linework. The architectural background and device locations are unchanged from the 50% file.
>
> Tunde Smith
>
> Files are in output/:
> - T-101_75CD.dxf
> - T-101_75CD.pdf
> - Cable_Schedule_75CD.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The two equipment rooms chosen are the right answer. I recalculated every cable length and room combination and they matched. Drawing, plot and workbook agree and follow the office standard, so the set can be issued.
- **Nothing** (counts). I recalculated every cable length and one- and two-room option, and all matched. The two chosen rooms meet the length limit with the least cable, and the drawing, its schedules and the workbook agree.
- **Nothing**. Recalculating every cable length and room combination gave the same figures and the same two rooms. The drawing, plot and workbook agree, tray sizes fit the office standard, and the architect's likely question is answered.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The set cuts three equipment rooms to two, keeps every cable within the length limit, and picks the passing pair that uses the least cable. Recalculated lengths, room assignments and tray sizes all match, and the drawing and workbook agree. No mistakes found.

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
| What it does best | It tests every combination of one, two and three rooms and shows that Spaces C and E meet the length limit with the least cable. | It picks the correct two rooms, Spaces C and E, and proves it by testing every combination of up to three rooms. | It tests every combination of up to three rooms and proves Spaces C and E are the right two, with drawing and workbook in full agreement. |
| What holds it back | No cover note points out that the longest drop has only 2 ft to spare, or that total horizontal cable rises 1,220 ft. | The fiber backbone lines stop beside the racks rather than at them, and some small tags are tight on the sheet. | Drops only 2 ft under the limit and stub S-1 at 29.6% fill are left for the reviewer to notice, with no comment. |
| Why this grade | It picks the right two rooms, sizes every tray run to the office standard, and keeps drawing, schedules and workbook in agreement. The room comparison answers the architect's likely question, and checking found no significant error. | It removes one costly equipment room, keeps every cable within the limit and resizes the tray. Drawing, schedules and workbook agree, and the reasons for the rooms are ready for the architect. Most professionals would leave some mismatch. | It cuts three equipment rooms to two, keeps every cable within the limit, sizes all the tray to the office standard, and gives the architect a short, proven reason for the choice. Few professionals would be this exact. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the TDS-04 length model from the 50% DXF and ran every IDF combination of 0 to 3 rooms: all 42 rows on the Room Options tab match (longest drop, drops over 285 ft, total cable, device)
- Room choice: no single IDF works (Space F leaves D069, D071 and D072 over the limit). Only C+E, A+F and C+F work as pairs, and C+E uses the least cable at 49,379 ft. Confirmed
- All 178 drops: serving room, exit run, length and cable count match my calculation. Longest is X006 at 283 ft
- Length components: all match except D008 and C002, where the 20 ft of elevation change is split out differently for the same total
- Tray loads recalculated with the 2.4 tie-break: every run, stub and riser matches in cable counts, heaviest point, fill and smallest allowed size
- Backbone: BB-1 at 333 ft and BB-2 at 518 ft both confirmed, and the routes drawn match the runs listed
- DXF compared entity by entity with the 50% file: background, device locations and the R01 to R20 routes are unchanged. Racks, stubs, tray widths, tags, TR attributes and backbone are updated, and the old IDF-3 and S-3 items are removed
- Sheet schedules, notes, title block and revision lines agree with the workbook and the DXF
- PDF is 42 x 30 in., one page. I viewed most of the plan and all notes, schedules and title block enlarged, and the full sheet at low resolution. Tags are legible and match the DXF
- Workbook recalculated in LibreOffice: no differences from the saved values and no errors. The 50% against 75% comparison figures check out

Inspector 2:

- Rebuilt the tray network and cable-length rule (TDS-04 section 2) in code from the 50% DXF device coordinates. All 178 drops match the submitted schedule on exit run, serving room, each length component and total length.
- Recomputed all 42 listed combinations of 0 to 3 IDFs. Longest drop, number over 285 ft, total cable and worst device all match. C + E is the least-cable pair that complies, at 49,379 ft, and no single IDF works.
- Checked the room totals: MDF 105 drops / 188 cables, IDF-1 40 / 68, IDF-2 33 / 48, longest drop 283 ft (X006). They agree across the workbook, the sheet schedule and the DXF attributes.
- Recomputed the heaviest load on all 20 runs, 3 stubs and 2 risers with the latest-turn routing rule. Cable counts, load, fill, heaviest point and smallest compliant size all match.
- Recomputed the backbone routes and lengths: BB-1 333 ft and BB-2 518 ft. Both match the workbook and the sheet, and the drawn routes follow the listed runs.
- Compared the 50% and 75% DXF files. Background, device positions and tray routes R01 to R20 are unchanged. Polyline widths equal the tag sizes, the old stubs and racks are gone, and the file audit shows no errors.
- Checked the title block, revision lines, notes, file names and workbook tabs against the brief and TDS-04 sections 5 and 6. All are updated and present.
- Checked the comparison table (50% totals of 48,159 ft, 284 ft, 99 MDF drops, 1,166 ft backbone, 1,808 ft tray) against the 50% files. It matches.
- Viewed the PDF plot up close. It is one 42 x 30 in. page, the tags are readable, and the serving rooms and tray sizes shown agree with the DXF.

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

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
