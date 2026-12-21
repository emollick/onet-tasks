# Lay out a plant distribution center

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Engineers](../README.md) › everyday assignment for O\*NET task 15865

> **O\*NET task:** Design plant distribution centers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Draw the rack and floor layout for a food plant's new finished goods warehouse, and prepare the rack schedule that suppliers will price from. |
|:---|:---|
| Employer (invented) | Kedzie Plant Design Group, Chicago, IL |
| To hand over | Layout drawing (DXF and PDF) and Excel rack schedule |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Delia Anderson <danderson@kedzieplantdesign.com>  
> **To:** James Bradley <jbradley@kedzieplantdesign.com>  
> **Date:** Tuesday, April 14, 2026, 8:52 AM  
> **Subject:** Fwd: Vranek DC, rack and floor layout for bid
>
> Good morning James,
>
> I'd love for you to take this one. Nicole has everything lined up, and it's a nice clean building to work in. Please do the full layout and the rack schedule, ready to go out. You can send it straight to Nicole and copy me. Thank you, I know it's in good hands.
>
> Delia
>
> ---------- Forwarded message ----------  
> **From:** Nicole Flores <nflores@kedzieplantdesign.com>  
> **To:** Delia Anderson <danderson@kedzieplantdesign.com>  
> **Date:** Monday, April 13, 2026, 4:37 PM  
> **Subject:** Vranek DC, rack and floor layout for bid
>
> Hi Delia,
>
> Joyce at Vranek has signed off on the basis of design for the finished goods DC in McCook, so we're ready for the layout. Three rack suppliers are waiting to price it, and Joyce will walk her shipping crew through the same sheet.
>
> Could your group send me, by noon Friday the 17th:
>
> 1. Drawing M-201, Rack and Floor Layout, as a DXF and a PDF plot
> 2. The rack schedule, as an Excel workbook
>
> Sections 7 and 8 of the basis of design say what goes on each. Issue it as Rev A, for bid.
>
> Attached:
>
> - 26-014_Basis_of_Design_Rev1.docx
> - A-101_Shell_Plan_RevB.dxf, and the PDF of it (Austin's current shell)
> - Vranek_item_palletization_2026-04-06.xlsx
> - FP-03_Storage_Limits_Memo.pdf (Timothy's sprinkler limits)
> - KPDG_Data_Sheet_14_Selective_Rack.pdf
> - Halvorsen_RS-40_Spec_Sheet.pdf
>
> Thanks so much, and please tell whoever picks this up that I appreciate it.
>
> Nicole

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-014\_Basis\_of\_Design\_Rev1.docx](inputs/26-014_Basis_of_Design_Rev1.docx) · Word document, 39 KB
- [A-101\_Shell\_Plan\_RevB.dxf](inputs/A-101_Shell_Plan_RevB.dxf) · CAD drawing (DXF), 124 KB
- [A-101\_Shell\_Plan\_RevB.pdf](inputs/A-101_Shell_Plan_RevB.pdf) · PDF, 250 KB
- [FP-03\_Storage\_Limits\_Memo.pdf](inputs/FP-03_Storage_Limits_Memo.pdf) · PDF, 3 KB
- [Halvorsen\_RS-40\_Spec\_Sheet.pdf](inputs/Halvorsen_RS-40_Spec_Sheet.pdf) · PDF, 3 KB
- [KPDG\_Data\_Sheet\_14\_Selective\_Rack.pdf](inputs/KPDG_Data_Sheet_14_Selective_Rack.pdf) · PDF, 4 KB
- [Vranek\_item\_palletization\_2026-04-06.xlsx](inputs/Vranek_item_palletization_2026-04-06.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-014\_Rack\_Schedule\_RevA.xlsx](output/26-014_Rack_Schedule_RevA.xlsx) · Excel workbook, 21 KB
- [M-201\_Rack\_and\_Floor\_Layout\_RevA.dxf](output/M-201_Rack_and_Floor_Layout_RevA.dxf) · CAD drawing (DXF), 464 KB
- [M-201\_Rack\_and\_Floor\_Layout\_RevA.pdf](output/M-201_Rack_and_Floor_Layout_RevA.pdf) · PDF, 1.3 MB

M-201\_Rack\_and\_Floor\_Layout\_RevA.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="M-201_Rack_and_Floor_Layout_RevA.dxf, page 1" width="420"></a>

M-201\_Rack\_and\_Floor\_Layout\_RevA.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="M-201_Rack_and_Floor_Layout_RevA.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> **To:** Nicole Flores  
> **Cc:** Delia Anderson  
> **Subject:** Vranek DC, M-201 and rack schedule, Rev A for bid
>
> Nicole,
>
> M-201 Rev A (DXF and PDF plot) and the rack schedule workbook are attached. The drawn and checked blanks on M-201 need initials before it goes to the suppliers. I dated the issue 04/17/2026, so change that if it goes out on another day.
>
> The layout has 138 bays in 13 rows and 1,112 pallet positions, against 1,102 needed:
>
> | Class | Needed | Bays | Levels, floor included | Provided | Top of load |
> |---|---|---|---|---|---|
> | S | 316 | 32 | 5 | 320 | 22 ft 8 in |
> | M | 618 | 78 | 4 | 624 | 22 ft 6 in |
> | T | 168 | 28 | 3 | 168 | 19 ft 4 in |
>
> All tops of load are under Timothy's 25 ft limit. The RS-40 can lift the heaviest pallet in each class to its top beam. Bay, frame, guard and post protector counts in the workbook match the DXF.
>
> **For Joyce**
> - **Class T has no spare positions.** It needs 168 and gets 168. One more bay would add six if she expects growth there.
> - **Where things go:** class M ships the most (about 75 of 120 pallets a day), so it sits closest to DH-1 through DH-4. Class S is next, and class T is farthest east.
>
> **For the suppliers**
> - **Building columns:** the four columns stand between back-to-back rows R3/R4 and R9/R10. Those two pairs use 24 in spacers; the other pairs use 12 in.
> - **Mixed row:** R9 has one M bay at the dock end and ten S bays. That calls for one F-30 frame at 240 in, the only one of its kind in the bill of material.
> - **Aisles:** I drew them at 9 ft 10 in load to load, which leaves 4 in over the minimum for installation.
>
> **What I assumed**
> - The two new items (vodka sauce and pepper snack pouch) are counted. The two discontinued items have no peak stock, so they add nothing.
> - The shipping office is 16 x 14 ft measured outside. The QA cage is 24 x 20 ft measured inside.
> - End-of-row guards are listed at the width across the frames, because Data Sheet 14 gives no guard length.
> - Leftover rack floor is marked FUTURE RACK on the west side and in the east and northeast.
>
> Files are in output/:
> - M-201_Rack_and_Floor_Layout_RevA.dxf
> - M-201_Rack_and_Floor_Layout_RevA.pdf
> - 26-014_Rack_Schedule_RevA.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 20 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The rack layout, pallet counts and parts list agree with each other and meet the stated limits, so suppliers can price from them. Only the blocked eyewash and the blank names need fixing before it goes out.
  - Shorten the guard rail or move the emergency eyewash so a splashed worker can reach it freely, then reissue both versions of the drawing. (15 minutes)
  - Fill in the blank "Drawn" and "Checked" names in the drawing's title block before it goes to bidders. (5 minutes)
- **20 minutes** (counts). The rack layout, counts and price list agree with each other and meet the stated limits, so suppliers can price them. Only the blocked eyewash and the blank names need fixing before the drawing goes out.
  - Shorten the guard rail or move the emergency eyewash in the battery charging area so it has an open path, then reissue both drawing files. (15 minutes)
  - Fill in the names of who drew and who checked the drawing, which are blank lines on a sheet marked for bid. (5 minutes)
- **20 minutes**. The rack sizes, counts and clearances hold up and match between drawing and workbook, so suppliers can price it. Two quick drawing fixes remain: a blocked emergency eyewash and blank names on a sheet going out for bid.
  - Shorten the guard rail or move the emergency eyewash in the battery charging area so it can be reached freely, then save the drawing and its PDF again. (15 minutes)
  - Fill in the names of who drew and who checked the drawing in its title block, on both the drawing file and the PDF. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. In the battery charging area, the emergency eyewash is drawn behind the guard rails, reachable only through a gap of about 17 inches. Someone splashed with acid needs an open path, so the rail should stop short or the eyewash should move. *(reasoning or advice)*

Slips that would do no harm:

1. The drawing is issued for bid with the "Drawn" and "Checked" names left as blank lines. The firm's usual title block, which the request asked for, shows both names. *(missing)*

The verdict: The rack layout and schedule are sound: pallet counts, beam and frame sizes, clearances and parts quantities all check out and match each other. The emergency eyewash is boxed in behind guard rails and should be opened up, and two title block names are blank.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Pallet classes, rack sizes, positions and material counts are all correct, and the drawing and linked workbook agree row by row. | Rack sizes, bay counts and bill of material follow the design rules and agree between drawing and workbook, so suppliers can price straight from them. | Rack sizes, bay counts and bill of material are correct, agree between drawing and workbook, and can be priced straight away. |
| What holds it back | The battery-area eyewash sits behind guard rails with only a narrow gap to reach it, a safety fault that needs correcting. | The battery area eyewash sits behind guard rails with only a 17-inch gap, so an acid-splashed worker could not reach it freely. | The battery-area eyewash sits behind guard rails with only about a 17-inch gap, so an acid-splashed worker could not reach it quickly. |
| Why this grade | Suppliers can price directly from it: the rack sizes, clearances and counts check out against the source files. The blocked eyewash and blank sign-off names are quick fixes that don't change the rack or the bid. | The rack layout, sizing and parts counts are right, match each other and are ready to price. The blocked eyewash is a real safety slip, but it is a quick local fix that does not affect bids. | Stock classes, rack strength, clearances and quantities check out against the source files, and suppliers can bid from it. The blocked eyewash is a real safety slip, but moving a short rail fixes it without touching the rack. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Storage counts, rack sizes, height limits and aisle widths agree with the client's data and rules. The drawing and the pricing workbook match each other. Only the routine sign-off initials are blank, so suppliers can price from it.
- **Nothing** (counts). The storage numbers, rack sizes, heights, clearances and floor spaces match the request and its source documents. The drawing and the pricing workbook agree, so suppliers can bid from them once the usual sign-off initials are added.
- **Nothing**. Storage counts, rack sizes, heights and clearances agree with the client's data and the fire limits. The drawing and parts list match, so suppliers can price from them. Only the routine sign-off initials remain.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The drawing and rack schedule are ready to bid from: pallet counts, rack sizes, load heights and clearances all follow the project's rules, and the quantities match between the two files. No mistakes were found.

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
| What it does best | Pallet counts, rack sizing, clearances and parts quantities all check out against the source files and agree across drawing, workbook and message. | Pallet needs, rack sizes, row layout and bill of material all agree with each other and with the source rules, so suppliers can price directly. | Rack sizes, pallet positions and parts counts are correct and agree across the drawing, the workbook and the cover message. |
| What holds it back | The sheet is dense with small text, and the drawn and checked initials are left blank for someone else to complete. | The tallest pallet class has no spare positions, and some plan text and dimensions are small and crowded for a shipping crew walk-through. | The sheet is dense, with small lettering and floor spaces only partly dimensioned, and the drawn and checked initials are left blank. |
| Why this grade | Suppliers could price from this as it stands. The rack holds the required stock, respects fire, truck and aisle limits, fits around the columns, and every count matches. Most professionals would leave a mismatch or missed clearance somewhere. | I recalculated the pallet counts, rack strengths, heights and truck limits, and they hold. The drawing and parts list agree, building columns are handled neatly, and everything requested is there, ready to bid after initials. | Suppliers could price from this as it stands. Storage needs, rack strength, fire limits and aisle widths all check out, building columns are neatly avoided, and every count matches. Most professionals would leave a mismatch or two. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 44 items' load height, weight and class from FG-PAL-02: peak S 284, M 556, T 151; needed 316, 618, 168. Matches the work.
- Heaviest pallet with stock per class: 2,268, 2,911.2 and 1,900 lb. Matches. The discontinued 1,916 lb item has zero stock and would not change any size.
- Beam levels: S 56/112/168/224, M 70/140/210, T 80/160. Lift-off clearance is 4 in or more, tops of load are 272/270/232 in, and one more level in any class would pass 300 in.
- Beam, frame, deck and frame-height picks checked against Data Sheet 14, including the shared F-30 x 240 in R9. All correct.
- RS-40 capacity at 230 in and 216 in fork height: 3,200 and 3,500 lb, both above the loads. OK.
- DXF block counts: 32 S, 78 M and 28 T bays; frames 31/34/85/1; 26 post protectors; guards 8/4/2. All match the workbook.
- Bill of material recomputed: 836 beams, 836 decks, 204 spacers, 14 guards, 604 anchors. Formulas trace correctly and nothing is double counted.
- DXF geometry: row offsets, 118 in load-to-load aisles, 12 ft cross aisles clear of guards, 4 in column clearance, and no frame or spacer at a column. All dimension text matches the measured values.
- Floor spaces: 4 lanes of 20 pallets, 10 receiving, 12 infeed, 14 ft dock setback, 42 in walkways. Cage, charging, office, empties and wrap sizes are right. Panel, man door and riser door clearances are held.
- Shell in M-201 compared with A-101 Rev B: same origin, walls, doors, columns and panel.
- Class placement: ship rate per position is M, then S, then T, and the row distances to DH-1 to DH-4 follow that order.
- PDF is 42 x 30 in and plots at 1/8 in = 1 ft. Plan, elevations, notes and tables are legible and agree with each other.
- Message claims (counts, tops of load, 75 of 120 pallets a day, spacers, mixed row, assumptions) checked against the files. All true.

Inspector 2:

- Recalculated load heights, weights and peak stock for all 44 items: S 284, M 556, T 151 pallets. Needed positions 316 / 618 / 168 match the submission.
- Heaviest pallets with stock: S 2,268 lb, M 2,911 lb, T 1,900 lb. These match.
- Worked out levels, beam faces, beam elevations, frame types and frame heights from Data Sheet 14. All three bay types are right, and one more level in any class would break the 25 ft limit.
- Checked RS-40 capacity at 230 in (3,200 lb) and 216 in (3,500 lb) against the pallet weights. Both are adequate.
- Minimum bays are 32 / 78 / 28, the same as provided.
- Counted bays, frames, spacers, guards and protectors in the DXF plan, leaving out the legend samples. They match the workbook row by row.
- Recalculated the bill of material: 151 frames, 836 beams, 836 decks, 204 spacers, 26 protectors, 14 guards, 604 anchors. All correct, the formulas trace, and there are no error cells.
- Measured the DXF: rack aisles 118 in load to load, cross aisles 144 in, dock wall to first staged pallet 168 in, walkways 42 in, column to load 4 in, walls 12 in. All meet the minimums.
- Compared the shell geometry with A-101 Rev B. It is identical, with the same origin and units.
- Checked floor spaces for size, pallet count and location: staging 4 x 20, receiving 10, infeed 12, cage, battery, office, empty pallets, wrap. All comply, as do the panel, riser door and man door clearances.
- Compared row offsets and row lengths in the workbook with the DXF coordinates. All 13 rows match.
- Checked the PDF sheet size (42 x 30 in) and 1/8 in scale, and viewed the sheet enlarged. It is legible, with no conflicting text.
- Checked the statements in the message against the files. They hold.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Positions needed: S 316, M 618, T 168 (1,102 total). Loaded height = Hi x case height + 5.5 in puts 13 items in S, 20 in M, 9 in T (2 DISC items carry no stock); peak stock 284 / 556 / 151 divided by 0.90, rounded up.
   - The work **agrees**
2. Levels including the slab: S 5, M 4, T 3, so 10, 8 and 6 positions per bay. One more level would put the top of load over the 25 ft limit in each class.
   - The work **agrees**
3. Top-of-beam elevations with the lightest adequate beams: S 56/112/168/224 in (top of load 272), M 70/140/210 in (top of load 270), T 80/160 in (top of load 232). Pitch = class height + 4 in lift-off + beam face, rounded up to 2 in.
   - The work **agrees**
4. Bays: S 32, M 78, T 28, total 138, giving 320, 624 and 168 positions (1,112 provided).
   - The work **agrees**
5. Beams, 96 in: S 4.0 in (pair load 4,536 lb, item 30162 at 2,268 lb), M 4.5 in (5,822 lb, item 30210 at 2,911 lb), T 3.5 in (3,800 lb, item 20310 at 1,900 lb).
   - The work **agrees**
6. Frames: S F-20 x 240 in (18,144 lb against 19,800), M F-30 x 216 in (17,467 lb against 23,500; F-20 fails at 15,600), T F-20 x 168 in (7,600 lb against 12,200). Shared frames take the taller and stronger.
   - The work **agrees**
7. Beam pairs: 128 of 4.0 in, 234 of 4.5 in, 56 of 3.5 in (418 total). Wire decks 836, of which the 468 in M bays are 3,000 lb because some M pallets exceed 2,500 lb. Frames, spacers, guards and anchors depend on the layout and must match the drawing; anchors = 4 x frames.
   - The work **agrees**
8. The layout fits with room to spare. One that works: 18 north-south row faces of up to 10 bays, three aisles per 56 ft column bay at about 9 ft 9 in load to load, grid 2 and 3 columns inside 24 in row spacers (18 in between loads), 174 bays possible after the infeed drop, about 36 left as future rack. M rows sit opposite DH-1 to DH-4 because M ships 74.9 of 120.1 pallets a day.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
