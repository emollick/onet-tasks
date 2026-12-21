# Plot the remaining Hudson tract from deeds

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Cartographers and Photogrammetrists](../README.md) › everyday assignment for O\*NET task 3526

> **O\*NET task:** Study legal records to establish boundaries of local, national, and international properties.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read a chain of recorded deeds, plot the farm and everything sold from it, and map what the seller still owns with its supported acreage. |
|:---|:---|
| Employer (invented) | Electric City Land Services, Inc., Scranton, PA |
| To hand over | 11 x 17 boundary exhibit map (PDF), State Plane DXF, and Excel closure sheet |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lauren Barnes, Wyoming Avenue Law Group, P.C.  
> **To:** Ama Pierce, Mapping, Electric City Land Services, Inc. <ama.pierce@electriccityland.com>  
> **Date:** Monday, November 9, 2026, 8:42 AM  
> **Subject:** Hudson tract, Greenfield Township: Exhibit B map needed by the 18th (your file 26-1187)
>
> Ama,
>
> We represent Elk Mountain Headwaters Conservancy. It is buying what Malia Hudson still owns of the old Mason farm on Hollow Church Road. Lucas Delgado in your office finished the abstract last week. His runsheet and the recorded copies are attached, and that is the complete chain.
>
> I need the boundary of what she has left, plotted from the deeds, for Exhibit B to the agreement of sale. The draft agreement says 91 acres, which came off the tax roll. I want the figure the deeds support.
>
> Send me:
>
> 1. The Exhibit B map. One 11 x 17 sheet, PDF. Nobody should have to hunt for the Hudson tract. Show the parcels that were sold off and the power line right-of-way, each with its book and page.
> 2. The same line work as a DXF on State Plane, for the Conservancy's GIS.
> 3. A closure sheet in Excel: every course of every tract, the error of closure and acreage for each, and the arithmetic down to the Hudson figure.
>
> This is a record plot, not a survey, so hold the deed calls. Brenda Pena's crew at the Conservancy tied the corners they could find in October. Use those only to put the plot on State Plane. Her exhibit requirements are attached too. Follow them.
>
> Ms. Hudson signs on the 23rd and I have to get the exhibit to her counsel first. Wednesday the 18th, end of day.
>
> Lauren Barnes
>
> Attachments:
> - Runsheet_26-1187_Hudson.xlsx
> - Recorded_Instruments_Hudson_Tract.pdf
> - MapBook27_p14_Mason_Minor_Subdivision.pdf
> - Corner_Ties_Oct2026.csv
> - EMHC_Boundary_Exhibit_Requirements.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Corner\_Ties\_Oct2026.csv](inputs/Corner_Ties_Oct2026.csv) · CSV table, 2 KB
- [EMHC\_Boundary\_Exhibit\_Requirements.docx](inputs/EMHC_Boundary_Exhibit_Requirements.docx) · Word document, 37 KB
- [MapBook27\_p14\_Mason\_Minor\_Subdivision.pdf](inputs/MapBook27_p14_Mason_Minor_Subdivision.pdf) · PDF, 6 KB
- [Recorded\_Instruments\_Hudson\_Tract.pdf](inputs/Recorded_Instruments_Hudson_Tract.pdf) · PDF, 23 KB · marked "simulated" for this repository
- [Runsheet\_26-1187\_Hudson.xlsx](inputs/Runsheet_26-1187_Hudson.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Closure\_Sheet\_Hudson\_26-1187.xlsx](output/Closure_Sheet_Hudson_26-1187.xlsx) · Excel workbook, 52 KB
- [Exhibit\_B\_Hudson\_Tract\_26-1187.pdf](output/Exhibit_B_Hudson_Tract_26-1187.pdf) · PDF, 44 KB
- [Hudson\_Tract\_26-1187\_SPCS\_PA\_North.dxf](output/Hudson_Tract_26-1187_SPCS_PA_North.dxf) · CAD drawing (DXF), 54 KB

Hudson\_Tract\_26-1187\_SPCS\_PA\_North.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Hudson_Tract_26-1187_SPCS_PA_North.dxf, page 1" width="300"></a>

Exhibit\_B\_Hudson\_Tract\_26-1187.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Exhibit_B_Hudson_Tract_26-1187.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Lauren,
>
> The deeds support **86.31 acres**, not 91. Please change the draft agreement; it is 4.69 acres high. I could not tell how the tax roll reached 91.
>
> The Exhibit B map, the DXF and the closure sheet are attached.
>
> | Tract | Deed | Acres |
> |---|---|---|
> | Parent tract, 1948 | DB 487 P 112 | 103.70 |
> | Less burying ground, Trustees of the Hollow Church | Luz. DB 131 P 402 | – 0.15 |
> | Less Lars James | DB 602 P 45 | – 5.03 |
> | Plus rear strip, James back to Mason | DB 1559 P 203 | + 1.11 |
> | Less Luis Bishop | DB 818 P 77 | – 9.77 |
> | Less Matthew Chapman, Lot 1 | DB 1274 P 516 | – 3.55 |
> | **Hudson tract** | Inst. 201214883 | **86.31** |
>
> The same subtraction using the acreages stated in the deeds gives 86.27. The 1948 description misses closing by 2.45 feet in 9,063, and I balanced that out by the compass rule.
>
> **Points for the agreement**
> - **Surface only.** The coal and other minerals were reserved in 1948. The agreement should convey the surface.
> - **Land not deducted.** The 86.31 acres includes 0.62 acre in the road right-of-way, 5.44 acres under the power line and 0.61 acre in Mason Lane. Ms. Hudson owns the lane, but Chapman has a right of way over its full width.
> - **Bishop's access.** He has a right of way over the farm road until he has other access. The deeds give no location or width, so the map has a note instead of a line. You may want to ask Ms. Hudson's counsel where it runs and whether he still uses it.
> - **Burying ground.** It cuts a notch in the east line. The Trustees also have a foot way along that line from the road, with no width stated.
>
> **How I read the deeds**
> - **Bishop.** I used the 1975 deed of correction. The 1974 deed misses closing by 243 feet because of a typing error.
> - **Lot 1.** Its bearings are on a 1988 compass reading, not the 1891 one in the parent deed. I turned them 5°15' to match, using the road line both deeds share.
>
> **Corners found**
> - All nine fit the plot within 1.3 feet. I used them only to turn and shift the plot onto State Plane, with no change of scale.
> - The pipe at no. 107 is no longer a boundary corner. Since the 1996 strip it sits inside the Hudson tract, 110 feet north of the present James corner. Please pass that to Brenda's crew.
>
> **Before you send it out**
> - The map is dated November 2026. Tell me if you want a specific day.
> - The DXF carries everything on the map except the dotted former James line, which is no longer a boundary. The road right-of-way limits are on the ESMT layer.
>
> Ama Pierce  
> Electric City Land Services, Inc.
>
> Files are in output/:
> - Exhibit_B_Hudson_Tract_26-1187.pdf
> - Hudson_Tract_26-1187_SPCS_PA_North.dxf
> - Closure_Sheet_Hudson_26-1187.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 3 |
| Without it | nothing | 0 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The boundary, the 86.31 acres and the deed references match the recorded deeds, and the client's exhibit rules are met. The missing dotted line marks no boundary; the typed side figures are correct. Neither affects the signing.
- **Nothing** (counts). The boundary and 86.31 acres follow the deeds, and the map meets the Conservancy's rules. The missing former line in the GIS file, typed-in easement acreages and small corner dots change nothing anyone would rely on.
- **Nothing**. The boundary, deed references and 86.31 acres hold up against the deeds, and the map meets the Conservancy's requirements. The missing dotted line is a former line, not a boundary, and the other faults change nothing anyone would do.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The DXF leaves out the dotted former James line that the PDF map draws around the 1.11-acre strip deeded back. The request was for the same line work, so it should be there; the strip's label now sits over empty space. Boundary and acreage are unaffected. *(missing)*
2. The closure sheet says its formulas are live, but the acreages inside the power line right-of-way, road and Mason Lane are typed in with no calculation or source. The figures are right, but should be calculated or marked as measured from the drawing. *(wording)*
3. The map legend shows a black dot for tract corners plotted from the deeds, but on the map those dots are barely wider than the heavy boundary line and disappear into it. They should be larger or drawn differently. *(layout or craft)*

The verdict: The map, drawing file and closure sheet correctly support 86.31 acres instead of 91, with the deeds read properly and the plot well placed on State Plane. The only faults are small: one former line missing from the drawing file, three untraceable side figures and hidden corner dots.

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
| What it does best | It reaches a sound 86.31 acres by using the corrected Bishop deed, restoring the strip deeded back, and reconciling two different compass norths. | It reaches a sound 86.31 acres from the deeds, handling the correction deed, returned strip and two compass datums, and proves the figure independently. | It gets the acreage right at 86.31, using the corrected Bishop deed, the strip deeded back and both compass bearings, with independent checks. |
| What holds it back | The GIS file omits the former James line drawn on the map, and three side acreages are typed in without any calculation. | The DXF omits the dotted former James line shown on the map, and a few right-of-way acreages are typed in without any calculation. | The DXF omits the dotted former James line shown on the map, and a few easement acreages are typed in without showing their source. |
| Why this grade | The lawyer can send this as it stands. The acreage is right and checked several ways, the deed traps are caught, the map is easy to read, and the remaining slips affect neither boundary nor acreage. | The lawyer gets a correct, clear map, a usable GIS file and a checkable acreage calculation. It avoids the traps in the old deeds that catch many professionals, and its few slips change nothing that matters. | The lawyer gets a defensible acreage, a clear one-sheet exhibit meeting the Conservancy's rules, and a full calculation trail. It avoids the traps in the old deeds that catch many professionals. The remaining slips affect nothing important. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The map, drawing file and closure sheet follow the deeds and the Conservancy's rules, and the 86.31 acres checks out. The faults are a faint legend symbol, some typed-in side figures and an overstated remark; none changes the exhibit's use.
- **Nothing** (counts). The map, the mapping file and the arithmetic agree on 86.31 acres, follow the deeds and meet the Conservancy's requirements. The confirmed faults are small and change no boundary, acreage or decision.
- **Nothing**. The map, computer drawing and closure sheet agree with the deeds and on 86.31 acres, and they meet the Conservancy's requirements. The known faults are small and would not change the exhibit or anyone's decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The closure sheet says its formulas are live, but the power line, road and lane areas and the plotted coordinates are typed in with no working. Changing a deed course would not update them. The figures I recomputed are correct. *(layout or craft)*
2. The message says the DXF holds everything on the map except one dotted line. It also lacks the acreage and found-corner tables, source notes, north arrow and the angles for turning deed bearings to grid. *(wording)*
3. The legend shows a solid dot for corners plotted from the deeds, but on the map those dots vanish into the equally thick black boundary. The one clear dot, in Mason Lane, only ends a label line and is not a corner. *(layout or craft)*

The verdict: The map, State Plane drawing and closure sheet correctly support 86.31 acres, and the deed traps are handled properly. The only faults are small: hard-to-see corner dots, some typed-in spreadsheet figures, and a message that overstates what the drawing file contains.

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
| What it does best | It reaches a well-checked 86.31 acres by handling the corrected Bishop deed, the returned James strip and the differing compass bearings correctly. | It reaches a sound 86.31 acres, handling the corrected deed, the returned strip and the differing compass bearings, and backs it with independent checks. | It gets every trap in the deeds right and proves the 86.31 acres by a second, independent run of the whole boundary. |
| What holds it back | A few side figures in the closure sheet are typed in without working, though the sheet says its formulas are live. | Easement, road and lane areas and plotted coordinates are typed into the closure sheet without working, though it says formulas are live. | A few closure sheet figures, such as the power line and lane areas, are typed in without working, though the sheet says formulas are live. |
| Why this grade | The acreage is right and cross-checked, the map is clear and meets the Conservancy's rules, and the message warns the lawyer about minerals, access and the draft's wrong figure. Only harmless slips were found. | The lawyer gets a correct, defensible acreage, a clear one-page exhibit meeting the buyer's rules, a usable mapping file and full arithmetic. It also flags legal points many mapmakers would miss. The remaining slips are harmless. | The map, GIS file and closure sheet are all usable as sent. The acreage is right and cross-checked, the client's requirements are followed, and the lawyer is warned about what affects the agreement. Only harmless slips remain. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all six tracts from the deed calls with my own compass-rule code: parent 103.703 ac / 2.45 ft, burying ground 0.15, James 5.031 / 0.25 ft, strip 1.108, Bishop 9.765, Lot 1 3.553 with curve segment. All match the sheet, and the total is 86.31 ac.
- Checked the 1974 Bishop deed as first written: it misses closing by 243.3 ft, as stated. The 1975 correction closes.
- Re-ran the State Plane best fit on the nine ties: rotation -8.195 degrees, misses 0.2 to 1.3 ft. This agrees with the map, the sheet and the 8°12' / 13°27' needle notes.
- Checked every remainder course on the map (728.20, 712.00, 726.50, 698.80, 382.00, 391.18) against the deed calls: all correct.
- Checked names, book and page numbers, tax IDs and adjoiners against the runsheet and recorded copies: no errors found.
- Parsed the DXF: required layers present, tracts are closed polylines, full State Plane coordinates, units set to US survey feet. TRACT measures 86.314 ac and the nine found points match the CSV.
- Checked the transmission right-of-way from the DXF and deed: 905 ft on the west line, 754.6 ft on the east line, second course about 1,057 ft, area 5.435 ac. Road 0.62 ac and lane 0.607 ac also check.
- Measured the PDF: 11 x 17, scale bar true at 1 inch = 300 ft. Zoomed over the whole sheet and found no overlapping or unreadable labels.
- Traced the workbook formulas: subtraction and closures are live and correct. Three area figures on the Acreage sheet and the plot coordinates are typed values.

Inspector 2:

- Recalculated closure and compass-rule acreage for every tract from the recorded deed calls: parent 103.70, burying ground 0.15, James 5.03, strip 1.11, Bishop 9.77, Lot 1 3.55, giving Hudson 86.31. All match.
- Checked the parent misclosure (2.45 ft in 9,063.45 ft) and the 1974 Bishop deed misclosure (243 ft). Both match, and using the 1975 deed of correction is right.
- Checked the Lot 1 bearing turn (5°15' from the shared road line) and the curve segment area, added to Lot 1 and subtracted from Hudson. Correct.
- Compared every course, book and page, owner, tax ID and adjoiner on the map with the deeds, runsheet and Map Book 27 p. 14. No discrepancies found.
- Re-ran the nine-point State Plane fit independently: rotation -8.1946 degrees, misses 0.19 to 1.29 ft. This matches the sheet, the map table and the message.
- Parsed the DXF: full State Plane coordinates, required layers, closed polylines, correct curve bulges. TRACT is 86.314 ac, PARENT 103.703 ac, and the out parcels agree with the map.
- Measured the power line right-of-way in the DXF: 905 ft and 755 ft ties, 1,310 ft and about 1,057 ft courses, 5.435 ac. Road half at 0.62 ac and Mason Lane at 0.607 ac also check.
- Viewed the map at high resolution and measured its scale: 1 in = 300 ft holds at 11 x 17, all 24 Hudson courses are labelled, and no labels are unreadable or collide.
- Checked the exhibit against the Conservancy's requirements: title block, grid north and needle relations, acreage table, source note, required statement and easements are all present.
- Traced the workbook formulas and checked the message's figures (86.27 from stated acreages, 4.69 ac difference). They hold.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Parent tract (DB 487 p 112, 7 courses in perches at 16.5 ft) computes to 103.70 acres after compass-rule balancing (103.77 unbalanced); misclosure about 2.45 ft in 9,064 ft, about 1:3,700. Deed recites 103 a. 100 p. (103.63).
   - The work **agrees**
2. Hudson tract contains 86.31 acres, not the 91 on the tax roll: 103.70 - 0.15 burying ground - 3.92 James net - 9.77 Bishop - 3.55 Chapman (arithmetic on rounded figures also gives 86.31; accept 86.2 to 86.4).
   - The work **agrees**
3. James holds 3.92 acres net: 5.03 acres out in DB 602 p 45 (misclosure about 0.26 ft), less the rear 110 ft strip of 1.11 acres that came back in DB 1559 p 203 and is part of the Hudson tract.
   - The work **agrees**
4. Bishop parcel is plotted from the correction deed DB 818 p 77 (third course N 17-10 W): closes within 0.01 ft, 9.77 acres. The 1974 deed (N 71-10 W) misses by about 243 ft and is superseded.
   - The work **agrees**
5. Chapman Lot 1 is 3.55 acres including the 0.04 acre curve segment (R 275, delta 38 deg, arc 182.39). Its 1988 magnetic bearings must be turned 5 deg 15 min counterclockwise to the 1891 meridian, because S 89-15 W in the 1989 deed is the same road line as S 84 W in DB 487 p 112.
   - The work **agrees**
6. Burying ground is 24 square perches, 0.15 acre, on the east line from 363 ft to 462 ft north of the road centre (22 to 28 perches), 66 ft deep, and is out of the tract.
   - The work **agrees**
7. The 100 ft power line right-of-way (DB 561 p 338) and the 50 ft Mason Lane are easements or burdens, not deductions. The land under both stays in the Hudson acreage.
   - The work **agrees**
8. Best fit of the parent corners to ties 101-104 and 106 turns deed north about 8 deg 13 min counterclockwise to PA North grid (grid azimuth = deed azimuth minus about 8.2 deg), residuals under 1 ft. Resulting unfound corners, in US survey ft: beginning corner about E 2,559,374 N 533,982; road angle about E 2,560,578 N 534,286.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
