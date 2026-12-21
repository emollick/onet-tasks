# Update a cemetery's two-scale water overlay map

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Surveying and Mapping Technicians](../README.md) › everyday assignment for O\*NET task 22107

> **O\*NET task:** Produce or update overlay maps to show information boundaries, water locations, or topographic features on various base maps or at different scales.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Replace outdated river, flood and drain lines on a cemetery's two map sheets, add contours and a no-dig line, and list the lots affected. |
|:---|:---|
| Employer (invented) | Gratiot Plat & Map Co., Detroit, MI |
| To hand over | Two-sheet PDF map set and DXF overlay drawing |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **10 minutes**, so 98.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 12 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Charles Richards, Fenmoor Cemetery  
> **To:** Lucas Vasquez, lucas@gratiotplat.com  
> **Cc:** Astrid Jacobs, astrid@gratiotplat.com  
> **Date:** Monday, October 19, 2026  
> **Subject:** New water map for Fenmoor
>
> Hey Lucas,
>
> Astrid says you're the one doing our water map over. The last one's from 2013. Since then we got new flood maps, the river took a bite out of the bank by Section L, and Pedro's crew has changed a bunch of drains. She's calling it job 26-117.
>
> Same two sheets as last time, please:
>
> - W-1, the river sections on the lot plat, 24x36 at 1"=50'
> - W-2, the whole grounds on the general plan, 11x17 at 1"=200'
>
> Keep the look of the old ones. Take the old river, ditch, pond and flood lines off and put the new ones on from the file Reggie ordered. Fix the drains from Pedro's write-up. He had to leave one dead pipe in the ground, so show it, but so nobody mistakes it for a live one.
>
> A couple of new things. The vault guys want ground contours, all the 2-footers on W-1 and just the 10s on W-2. And our board passed a rule: no digging within 60 feet of the top of the riverbank, our side. Draw that line on both sheets.
>
> On W-1, shade every lot the flood zone touches, even if it only clips a corner, and redo the lot list by section. Put a star on any lot the 60-foot line catches too. Anita in sales is pulling lots off the market straight from that list, so it has to match the map.
>
> What I need back is one PDF with both sheets, plus a DXF of just the new overlay, on our plat grid so it drops right onto either base drawing. Leave the bases alone.
>
> Everything's in the folder. Friday the 23rd would be great, the board meets the week after.
>
> Thanks man,  
> Charles
>
> Charles Richards  
> Superintendent, Fenmoor Cemetery

Files that came with it ([all of them as text](inputs-as-text.md)):

- [fenmoor\_base\_grounds\_200.dxf](inputs/fenmoor_base_grounds_200.dxf) · CAD drawing (DXF), 51 KB
- [fenmoor\_base\_river\_sections\_50.dxf](inputs/fenmoor_base_river_sections_50.dxf) · CAD drawing (DXF), 296 KB
- [fenmoor\_control\_13-038.csv](inputs/fenmoor_control_13-038.csv) · CSV table, 1 KB
- [fenmoor\_drain\_changes\_since\_2013.pdf](inputs/fenmoor_drain_changes_since_2013.pdf) · PDF, 190 KB
- [fenmoor\_water\_overlay\_2013.dxf](inputs/fenmoor_water_overlay_2013.dxf) · CAD drawing (DXF), 54 KB
- [fenmoor\_water\_overlay\_2013\_W1-W2.pdf](inputs/fenmoor_water_overlay_2013_W1-W2.pdf) · PDF, 70 KB
- [rbgx\_readme\_R26-0417.txt](inputs/rbgx_readme_R26-0417.txt) · text, 2 KB
- [rbgx\_tile\_R26-0417\_water\_flood\_contours.dxf](inputs/rbgx_tile_R26-0417_water_flood_contours.dxf) · CAD drawing (DXF), 305 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [fenmoor\_water\_overlay\_2026.dxf](output/fenmoor_water_overlay_2026.dxf) · CAD drawing (DXF), 432 KB
- [fenmoor\_water\_overlay\_2026\_W1-W2.pdf](output/fenmoor_water_overlay_2026_W1-W2.pdf) · PDF, 216 KB

fenmoor\_water\_overlay\_2026.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="fenmoor_water_overlay_2026.dxf, page 1" width="420"></a>

fenmoor\_water\_overlay\_2026\_W1-W2.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="fenmoor_water_overlay_2026_W1-W2.pdf, page 1" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="fenmoor_water_overlay_2026_W1-W2.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Charles,
>
> The new Fenmoor water map is done: one PDF with W-1 and W-2, and a DXF of just the overlay. I test-dropped the overlay onto copies of both base drawings and it landed right. The bases themselves are untouched.
>
> **Lots for Anita: 100 touched by the flood zone, up from 42 in 2013**
>
> A ★ means the 60-foot line catches the lot too.
>
> | Section | Count | Lots |
> |---|---|---|
> | K | 42 | 95-102, 111-119, 125-146, 147★, 148★, 149★ |
> | L | 42 | 82-86, 97-106, 113-124, 129★, 130★, 131★, 132-143 |
> | M | 16 | 118-123, 135-141, 143-145 |
> | N, P | 0 | none |
>
> This is the same list that's on W-1, and I checked it against the shading lot by lot. No lot is caught by the 60-foot line alone.
>
> **Decision for you**
> - **Do you want M-142 and M-146 held back too?** They miss the flood line by less than a foot, so they aren't shaded or listed. The flood line was traced from the published map and isn't good to a foot. I'd hold both until someone checks the published map.
>
> **What changed on the ground**
> - **River:** the bank has moved in as much as 17 feet, worst between Sections K and L and along the west half of L. The 60-foot line runs off the April 2026 bank, so it has to be redrawn if the bank moves again.
> - **Drains:** all of Pedro's changes are on, placed from his taped measurements. None of it was field-checked for this map.
> - **Dead pipe:** T-6 is a gray dotted line with X's, labeled DEAD on both sheets. Its replacement, T-8, is in the same green as the other live drains.
>
> **Good to know**
> - The river, flood and contour lines now show on both sides of the river. The 2013 map only showed your side.
> - The new file also has flood elevation lines, about 602 feet along your stretch. The 2013 map didn't carry those, so I left them off. They're easy to add.
> - Control point FC-7, the leaning one, is about 0.9 foot off, so I didn't use it. The other six agree within 0.05 foot.
> - In the DXF, the larger labels for the 200-scale plan are on their own layer, W-TEXT-200. It's turned off until you need it.
>
> **Before the board sees it:** the sheets are dated 10/23/2026, the day you asked for, so change that if they go out another day. "Checked" is blank for Astrid, and she should look it over first.
>
> Files are in output/:
> - fenmoor_water_overlay_2026_W1-W2.pdf
> - fenmoor_water_overlay_2026.dxf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Lot list, shading, stars, drains, dead pipe and no-dig line are all there and agree. The title only covers short bits of line across the river, off cemetery land, where nobody sells or digs.
- **Nothing** (counts). Lot shading, starred list, drains, dead pipe and no-dig line are all there and agree. The title covers some lines only on the far side of the river, where no lots or digging are affected.
- **Nothing**. The lot list, stars and 60-foot line match my own recalculation, and the drain changes and dead pipe are shown clearly. The title covers a few lines only on the far bank, where nobody at the cemetery digs or sells.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On both printed sheets, a white box behind the lower-left title hides parts of the new flood-zone and contour lines across the river, plus the floodway line on W-2. The lines should run through, or the title should move. No cemetery lot is affected. *(layout or craft)*

The verdict: The flood lines, 100-lot list, six starred lots, no-dig line and drain changes all check out against the source files, and the dead pipe is clearly marked. The only flaw is cosmetic: title backing hides some lines on the far riverbank.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The shaded lots, starred lots and section list all agree, so sales can pull lots straight from the sheet. | The shaded lots, the stars and the section-by-section lot list all agree, so sales can pull lots straight from the sheet. | The shaded and starred lots match the section-by-section list exactly, so sales can pull lots from it with confidence. |
| What holds it back | White boxes behind the lower-left titles blank out parts of the flood, floodway and contour lines across the river. | A white box behind the lower-left title blanks out parts of the new flood and contour lines across the river on both sheets. | White boxes behind the lower-left titles blank out parts of the new flood and contour lines across the river. |
| Why this grade | Everything asked for is there and correctly placed: new river and flood lines, moved drains, a clearly marked dead pipe, the no-dig line and a matching lot list. The only flaw is cosmetic and affects no lots. | Everything asked for is there and correct: fitted flood lines, moved drains, an unmistakable dead pipe, the 60-foot line and a matching lot list. The only flaw is cosmetic and lies across the river, away from any lot. | Both sheets and the overlay file are right where it counts: flood lines, drains, no-dig line and lot list. The dead pipe is unmistakable. The only confirmed flaw is cosmetic, across the river, away from any lot. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Flood lots, starred lots, drains and the 60-foot line all checked out against the source files. The dense shading in the drawing file matches the 2013 file's settings, and the hidden lines are across the river.
- **Nothing** (the middle answer). The flooded lots, 60-foot line and drains checked out against the source files. The dense shading in the drawing file matches the 2013 file's settings, and the title boxes hide only lines across the river.
- **Nothing**. Flooded lots, starred lots, the 60-foot line and drains match the source files, and the list matches the map. The dense shading in the drawing file copies the 2013 file's settings. The hidden lines are across the river.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. In the DXF, select all 100 lot shadings together, set them to the layer's magenta, widen the line spacing to match W-1, then check readability over both base drawings.
- **10 minutes** (counts). Select all 100 lot shadings in the DXF, change them to the magenta layer color, widen the line spacing to match W-1, then test over both base drawings.
- **12 minutes**. In the DXF, select all 100 lot fills together, set them to the layer's magenta with wide line spacing like W-1, then re-save and check lot numbers over the lot drawing.

### Confirmed mistakes

Mistakes that matter:

1. In the DXF overlay, the flooded lots are filled with tightly packed black or white lines, not the light, open magenta shading on sheet W-1. Dropped onto the lot drawing, all 100 lots turn nearly solid black and their numbers are barely readable. *(does not work)*

Slips that would do no harm:

1. On both PDF sheets, white boxes behind the lower-left titles blank out parts of the flood, floodway and contour lines on the far bank. The lines should run through or the titles should move. No cemetery lots are affected. *(layout or craft)*

The verdict: The map is accurate: the 100 flooded lots, six starred lots, 60-foot line, drains and dead pipe all check out, and the PDF reads clearly. The main fault is the DXF's lot shading, which is nearly solid black and hides lot numbers.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | worse |
| What it does best | The lot list, shading and 60-foot stars all match and are correct, and two near-miss lots are flagged for a decision. | The lot list, shading and stars all agree, and two lots missing the flood line by under a foot are flagged for a decision. | The flood lot list matches the map exactly, stars included, and two lots missing the flood line by under a foot are flagged. |
| What holds it back | In the DXF, flooded lots fill with dense, near-solid hatching that hides lot numbers when dropped on the lot plat. | In the DXF overlay, flooded lots fill with near-solid black or white hatching that makes their numbers hard to read on the lot drawing. | In the DXF overlay, the flooded-lot hatching is so dense that those lots turn nearly black and hide their numbers on the base drawing. |
| Why this grade | The flood lots, no-dig line and drains are placed correctly, and both sheets are clear and ready for checking. The heavy DXF shading is a nuisance, but it repeats the 2013 file's setting and is quickly fixed. | Both sheets are correct, complete and match the old look, and sales can rely on the lot list. The overlay file's heavy shading is a quick fix, with the same settings as the 2013 file. | The printed maps, lot list, drains and no-dig line are right and ready to use. The CAD overlay lands correctly, but its near-black lot shading, carried over from the 2013 file, needs a quick fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- State plane to plat fit: solved it myself from FC-1 to FC-6. Residuals are 0.04 ft or less and FC-7 is off 0.86 ft. The overlay line work matches my transformed tile to 0.00 ft.
- River, ditch, pond, flood and contour layers: all are complete within the map window and contour elevations are correct.
- Flooded lots: intersected all 786 lots with Zone AE. I got the same 100 lots (K 42, L 42, M 16). List, DXF hatches and message agree.
- 60-ft line: it is 60.0 ft from the cemetery-side bank throughout. The same 6 starred lots are caught, and none is caught by the line alone.
- Near misses: M-142 is 0.51 ft and M-146 is 0.84 ft outside Zone AE, as the message says.
- Drains: CB-4, CB-10, MH-1, CO-1, OF-1, OF-4 and OF-5 all check against Pedro's ties. T-6 is shown as dead on both sheets.
- Bank movement: maximum is about 17.5 ft near the K/L gap, as stated.
- PDF: page sizes, plotted scales, scale bars, north arrows, legends, notes and title blocks are all correct.
- DXF: it opens with no audit errors. Overlaid on the 50-scale lot base it registers correctly, but the lot shading plots nearly solid black.
- Page images: lines on the far bank are blanked out behind the lower-left title text on both sheets.

Inspector 2:

- Refitted state plane to plat grid from FC-1 to FC-6: worst residual 0.04 ft, FC-7 off 0.86 ft. This matches the message.
- Transformed every RBGX bank, water edge, ditch, pond, Zone AE, floodway and contour line: the overlay DXF matches at every vertex checked, with correct elevations.
- Intersected all 786 lots with Zone AE: 100 lots (K 42, L 42, M 16). These are identical to the sheet list, the message table and the DXF hatches.
- Buffered the north top of bank by 60 ft: the no-dig line holds 60.0 ft throughout. It catches K-147 to K-149 and L-129 to L-131 only, which matches the stars.
- Near misses confirmed: M-142 is 0.51 ft and M-146 is 0.84 ft outside the flood line, as the message says.
- Recomputed Pedro's ties for CB-4, CB-10, MH-1, OF-1, OF-4, CO-1 and OF-5: all are placed correctly. Unchanged drains match 2013, and T-6 is shown dead with the old OF-3 headwall.
- Bank movement against 2013 peaks at about 17.5 ft near E 5870, which agrees with the message.
- PDF page sizes are 24x36 and 11x17. Scales measure 1 in = 50 ft and 1 in = 200 ft. Legends, notes, labels and title blocks were read at high zoom and are legible.
- DXF audit is clean: overlay layers only, feet, W-TEXT-200 off as stated. The lot hatch properties were compared with the PDF and with the 2013 DXF.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. State plane to plat grid fit from FC-1 to FC-6 (FC-7 is recorded as leaning and not used): scale about 1.00008, rotation about 2.236 degrees clockwise going from state plane to plat, residuals under 0.05 ft. FC-7 misses the fit by about 0.86 ft. Units are international feet.
   - The work **agrees**
2. Lots touched by the new Zone AE: 100 in total (2013 sheet had 42). Found by intersecting the transformed FLD\_ZONE\_AE polygon with the B-LOT polygons; the closest untouched lot clears by about 0.5 ft.
   - The work **agrees**
3. Section K, 42 lots: 95-102, 111-119, 125-149. Section L, 42 lots: 82-86, 97-106, 113-124, 129-143. Section M, 16 lots: 118-123, 135-141, 143-145. Sections N and P: none.
   - The work **agrees**
4. Starred lots, also caught by the line 60 ft landward of the new north top of bank: K 147, 148, 149 and L 129, 130, 131. All six are in Zone AE. Using the 2013 bank would miss them.
   - The work **agrees**
5. New drain structures in plat grid (E, N), from the ties: MH-1 6765.0, 5487.0; OF-4 6790.0, 5063.1; CB-10 6320.0, 5775.0; CB-4 moved to 6236.0, 5487.0; OF-1 moved to 5840.0, 5202.6; CO-1 5980.0, 5239.0; OF-5 6271.6, 5239.0. OF-1 and OF-4 fall on the new top of bank and OF-5 on the ditch line, which checks the fit.
   - The work **agrees**
6. T-6 (CB-7 to old OF-3) stays on the map in its own abandoned style with its own legend entry. T-8 (12 in HDPE), T-9 (6 in PVC) and UD-1 (4 in perforated) are added, T-2 is shortened, and T-3 and T-4 are re-ended on the new CB-4. T-1, T-5 and T-7 do not change.
   - The work **agrees**
7. The north bank has moved landward by up to about 17 ft since 2013, next to the gap between Sections K and L and the west part of L (plat E about 5866).
   - The work **agrees**
8. W-1 carries all 2 ft contours with the 10 ft index lines heavier. W-2 carries only the 600, 610, 620 and 630 contours. Sheets measure true at 1 in = 50 ft on 24x36 and 1 in = 200 ft on 11x17, and the DXF is in plat grid feet with no base line work in it.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
