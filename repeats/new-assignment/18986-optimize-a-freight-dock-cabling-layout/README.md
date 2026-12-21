# Optimize a freight dock cabling layout

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 18986 of [Computer Network Architects](../../../jobs/15-computing-and-math/15-1241.00-computer-network-architects/README.md)

> **O\*NET task:** Use network computer-aided design (CAD) software packages to optimize network designs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/15-computing-and-math/15-1241.00-computer-network-architects/18986-everyday-optimize-the-distribution-center-cabling/README.md).

| What was asked | Rework a consultant's CAD cabling sheet for a truck terminal so it uses the fewest telecom enclosures and least cable, then reissue the drawing and drop schedule. |
|:---|:---|
| Employer (invented) | Corydon Freight Lines, Inc., Indianapolis, IN |
| To hand over | Revised cabling layout drawing (DXF and PDF plot) and Excel drop schedule |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Diana Hollis, Director, Network Engineering  
> **To:** Brandon Robertson, Network Architect  
> **Date:** Monday, July 13, 2026  
> **Subject:** IND-2 dock cabling, sheet T-101: optimization and Rev C
>
> Brandon,
>
> Fall Creek's 60 percent sheet for the Harding Street dock, T-101 Rev B, uses five telecom enclosures. Each one costs us about \$24,000 installed, and I believe the dock can be served with fewer. Facilities has also withdrawn two of the five locations.
>
> Please take over the drawing file, optimize the layout, and reissue it as Rev C for bid.
>
> - Use the fewest enclosures that will serve every dock drop under NET-STD-114, at locations on Randy Salazar's approved list.
> - With that number fixed, choose the locations and the home assignments that give the least total Category 6A footage.
> - I have released 24 ports on the MDF switch stack for dock drops. Rev B did not use them. Please do so where it helps.
> - Incorporate the device changes in Joyce Jimenez's request, OCR-IND2-031.
> - The existing tray and J-hook pathways remain as they are.
>
> Please send me the following by the end of Friday, July 17:
>
> 1. T-101 Rev C as a DXF file, complete and ready to issue, following the sheet conventions in the standard.
> 2. A PDF plot of the same sheet at full size.
> 3. The Rev C drop schedule in Excel, in the same form as Rev B.
>
> Date the sheet July 17, with the status "Issued for Bid". You are the drafter of record and I will be shown as checker. The package goes to the cabling contractors on Monday, July 20, and they will price directly from the sheet and the schedule, so the two must agree.
>
> The Rev B drawing and schedule, the standard, Randy's message and the change request are attached.
>
> Thank you,
>
> Diana Hollis  
> Director, Network Engineering  
> Corydon Freight Lines, Inc.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Drop\_Schedule\_RevB.xlsx](inputs/Drop_Schedule_RevB.xlsx) · Excel workbook, 26 KB
- [IND-2\_approved\_enclosure\_locations.eml](inputs/IND-2_approved_enclosure_locations.eml) · email, 2 KB
- [NET-STD-114\_Dock\_Cabling\_Layout.docx](inputs/NET-STD-114_Dock_Cabling_Layout.docx) · Word document, 39 KB
- [OCR-IND2-031\_Device\_Changes.pdf](inputs/OCR-IND2-031_Device_Changes.pdf) · PDF, 4 KB
- [T-101\_RevB.dxf](inputs/T-101_RevB.dxf) · CAD drawing (DXF), 394 KB
- [T-101\_RevB.pdf](inputs/T-101_RevB.pdf) · PDF, 803 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Drop\_Schedule\_RevC.xlsx](output/Drop_Schedule_RevC.xlsx) · Excel workbook, 26 KB
- [T-101\_RevC.dxf](output/T-101_RevC.dxf) · CAD drawing (DXF), 410 KB
- [T-101\_RevC.pdf](output/T-101_RevC.pdf) · PDF, 987 KB

T-101\_RevC.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="T-101_RevC.dxf, page 1" width="420"></a>

T-101\_RevC.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="T-101_RevC.pdf, page 1" width="420"></a>

Covering note. The graders did not see it.

> Diana,
>
> T-101 Rev C is ready for your check. Three enclosures serve every dock drop, down from five, for about \$72,000 installed instead of \$120,000. I checked the sheet and the schedule against each other, and they agree on every drop's position, home and length.
>
> | | Location | Drops | Cables | Limit | Cat 6A ft | Longest ft | Fiber ft |
> |---|---|---|---|---|---|---|---|
> | TE-1 | B-3 | 40 | 49 | 76 | 7,523 | 272 | 328 |
> | TE-2 | B-13 | 57 | 72 | 76 | 12,480 | 272 | 424 |
> | TE-3 | B-20 | 42 | 55 | 76 | 7,055 | 248 | 760 |
> | MDF | Room 104 | 17 | 24 | 24 | 4,151 | 272 | – |
> | **Total** | | **156** | **200** | | **31,209** | **272** | **1,512** |
>
> **Why three enclosures**
> - Two enclosures plus the 24 MDF ports can take only 176 of the 200 cables.
> - I tested every combination of three approved locations. Only five work, and this one uses the least cable. The next best is B-3, B-12 and B-20 at 31,341 ft.
> - No drop can be re-homed to shorten the total.
>
> **What it costs**
> - **More cable:** Rev C has 4,927 ft more Cat 6A than Rev B, partly from the seven net cables Joyce added. The best four-enclosure layout would save 3,544 ft, which does not pay for a \$24,000 enclosure.
> - **Little spare capacity:** All 24 MDF ports are used, and no three-enclosure layout works without MDF ports. TE-2 has room for four more cables under the 80 percent rule. Later additions near mid-dock will be tight.
>
> **For your check**
> - **Scale 4:** The building background still shows the scale outline in its old position, because the standard bars us from editing that layer. FS-04 is at its new position, and note 13 on the sheet explains this. Facilities should update the background.
> - **AP-22:** I used the 10 ft mounting height in Joyce's request. The other access points are at 22 ft.
> - **AP-16:** It is the same length to TE-2 or TE-3, so I homed it to TE-3, which has more spare capacity.
> - **Enclosure numbers:** They are reassigned from west to east, so TE-1, TE-2 and TE-3 are not the Rev B enclosures of the same name. Note 11 warns the bidders.
> - **Revision clouds:** I also clouded the old positions of the two moved devices. SP-06 and LP-09 share one cloud.
> - **Drafting cleanup:** I moved the AP-15 tag, which overlapped two others on Rev B. I also trimmed the east plan at the match line.
>
> The title block shows BR as drafter and DH as checker, so please complete your check before the package goes out Monday. I checked the DXF with software other than AutoCAD, so please have someone open it there once before release.
>
> Files are in output/:
> - T-101_RevC.dxf
> - T-101_RevC.pdf (42 x 30 in.)
> - Drop_Schedule_RevC.xlsx
>
> Brandon

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Three cabinets is the fewest possible, and recalculation confirmed the locations and assignments give the least cable. Every device change is in, and the drawing and schedule agree, so contractors can price from them.
- **Nothing** (counts). An independent recalculation confirmed three cabinets is the minimum and 31,209 feet the least cable. The drawing and schedule agree on every device, all ten requested changes are in, and the sheet is ready for contractors to price.
- **Nothing**. An independent recalculation confirmed three cabinets is the minimum and this layout uses the least cable. Every device change is in, and the drawing, plot and schedule agree, so contractors can price from them.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The package is ready for bid: it cuts five enclosures to three at approved columns, with the least possible cable (31,209 ft). Every device change is included, and the drawing, plot and schedule agree. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the true minimum, three enclosures and 31,209 ft of cable, and the drawing, plot and schedule agree on every drop. | It reaches the true minimum: three enclosures and 31,209 ft of cable, with drawing and schedule agreeing on all 156 drops. | It finds the true minimum: three enclosures at B-3, B-13 and B-20 with 31,209 ft of cable, and the sheet and schedule agree on every drop. |
| What holds it back | It has no cover note giving Diana the savings or the runner-up locations, and a few plot labels sit tight against linework. | No cover note explains why three enclosures is the minimum or flags the unmoved scale outline, beyond a note on the sheet. | It gives the director no short note on why three enclosures is the minimum or how the alternatives compared, and a few drawing tags are crowded. |
| Why this grade | An independent recalculation confirmed the fewest enclosures and the least cable possible. All ten device changes are in and marked, and the contractors can price from it as is. Most professionals would miss the exact optimum or leave mismatches. | My independent recalculation found no cheaper layout, and every cable length checked out. All ten device changes are shown and marked, and the sheet follows the standard. Most professionals would miss the exact minimum or leave a mismatch. | My independent recalculation confirmed the fewest enclosures and the least cable. All ten device changes are in and clouded, the drawing and schedule match, and contractors can price from it. Most professionals would miss the exact optimum or leave mismatches. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Length model: built the pathway network from the Rev B DXF. It reproduces pathway run and stub for all 154 Rev B drops.
- Fewest enclosures: Rev C has 200 cables. Two TEs plus the MDF hold at most 152 + 24 = 176, so three TEs is the minimum. Matches the submission.
- Optimum: solved every three-site combination of approved columns as an integer program. Best is B-3, B-13, B-20 at 31,209 ft (next best 31,341 ft). Matches the submission.
- Drop schedule: all 156 rows recalculated for run, stub, vertical, allowance, length and cable total. No differences; longest cable is 272 ft against the 295 ft limit.
- Workbook formulas: every row formula and total range is correct and covers all rows. Enclosure totals recalculate to 49/72/55/24 cables and 7,523/12,480/7,055/4,151 ft.
- Port limits: TEs carry 49, 72 and 55 cables against a limit of 76. The MDF carries 24 of the 24 released ports.
- OCR-IND2-031: all 10 changes are in the schedule and the DXF with the right coordinates, cable counts and heights. DT-19, DT-33 and LP-07 are retired.
- DXF against schedule: all 156 device blocks match on position, HOME, TYPE, CABLES and MOUNT\_HT. No extras, omissions or duplicates.
- Zone outlines: every dock device and every TE falls inside the zone of its HOME, and the zones do not overlap.
- Fiber: routes end at the right columns. Lengths recalculate to 328, 424 and 760 ft, total 1,512 ft.
- Background and pathway layers are unchanged from Rev B.
- Clouds and revision triangles: every added, moved and removed device is marked. The legend covers the symbol.
- Title block, revision table, enclosure schedule and notes: date, status, drafter, checker, prepared-by and circuits are all correct, and the Rev A and B rows are kept.
- PDF: 42 x 30 in., same size as Rev B. Inspected the full sheet and enlarged crops of the revised areas; it is legible and agrees with the DXF and the schedule.

Inspector 2:

- Rebuilt the pathway network from the Rev B DXF and recomputed every Rev B run and stub: all match, so the length model is valid.
- Minimum enclosures: 200 cables against 2 x 76 + 24 = 176, so two TEs cannot work; three are feasible. The submission uses three.
- Solved the exact assignment for every 3-site combination of the 13 approved locations, with the 76/38/24 port caps and 295 ft limit: the best is B-3, B-13, B-20 at 31,209 ft (next best 31,341 ft). The submission matches.
- Recomputed all 156 drop rows (X, Y, height, cables, run, stub, vertical, length): no differences. Longest cable is 272 ft.
- Checked the enclosure totals for drops, cables, footage, longest and fiber (328/424/760): the workbook, sheet table and my figures agree, including after recalculation.
- Applied all 10 OCR-IND2-031 changes: 3 removed, 2 moved and 5 added, at the right coordinates, cable counts and heights, with retired IDs not reused.
- Compared all 156 DXF device blocks with the schedule on position, HOME, TYPE, CABLES and MOUNT\_HT: no mismatches.
- Serving zones: every device falls inside only its home zone, there is an MDF zone, and the zones do not overlap.
- Building background and pathway layers are identical to Rev B, and the DXF audit shows no errors.
- Title block, revision table, notes, emergency circuits, revision clouds and triangles follow the brief, the standard and the facilities list.
- PDF is 42 x 30 in., full size. Checked at 150 dpi in sections: legible and consistent with the DXF.
- Workbook keeps the Rev B form (Drops, Enclosures, Types); formulas cover the full row range and all rows show Y for the 295 ft limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Fewest enclosures is 3, down from 5. Two cannot work: 2 x 76 + 24 MDF = 176 cables against 200 required, and no pair of approved locations plus the MDF reaches every drop within 295 ft.
   - The work **agrees**
2. Locations are B-3 (TE-1), B-13 (TE-2) and B-20 (TE-3), plus the MDF. Only five sets of three approved locations are feasible; the next best, B-3/B-12/B-20, needs 31,341 ft. The MDF is needed: without it no set of three works.
   - The work **agrees**
3. After the 10 changes in OCR-IND2-031 (3 removed, 2 moved, 5 added) Rev C has 156 drops and 200 cables; Rev B had 154 and 193.
   - The work **agrees**
4. Least total Category 6A is 31,209 ft by the NET-STD-114 measure (Rev B: 26,282 ft with five enclosures). Longest cable is 272 ft, so every drop is under 295 ft.
   - The work **agrees**
5. Cables by home: TE-1 49, TE-2 72, TE-3 55, MDF 24. Footage 7,523 / 12,480 / 7,055 / 4,151. AP-16 is equal (212 ft) to TE-2 or TE-3, and CM-05, CM-08 can trade into the MDF at equal total, so small differences in these splits are correct if the total is 31,209 ft.
   - The work **agrees**
6. The 24 released MDF ports are the binding limit: 31 cables are nearest to the MDF, so 7 must go to TE-1 or TE-2, chosen for the least added length. No enclosure passes 76 cables.
   - The work **agrees**
7. Backbone fiber, 12F OS2, pathway run plus 40 ft: TE-1 at B-3 328 ft, TE-2 at B-13 424 ft, TE-3 at B-20 760 ft, total 1,512 ft (Rev B 2,072 ft).
   - The work **agrees**
8. Rev C sheet: title block Rev C, 07/17/2026, Issued for Bid, drawn BR, checked DH, prepared by Corydon Network Engineering; new revision row; schedule, zones (including MDF), HOME attributes and fiber routes updated; changed devices clouded; A-\* layers untouched; HOME values match the workbook.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
