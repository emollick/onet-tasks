# Prepare two groundwater maps for different readers

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21725

> **O\*NET task:** Select cartographic elements needed for effective presentation of information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | From one crowded project geodatabase, choose and lay out the map elements for a technical report figure and a plain-language neighborhood handout about solvent in groundwater. |
|:---|:---|
| Employer (invented) | Harrods Fork Engineers, Inc., Louisville, KY |
| To hand over | Two print-ready PDF maps: an 11x17 report figure and a letter-size public handout |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 9) |
| Left for a person after the AI | **10 minutes**, so 98.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#26-0417-kessler** · Monday, September 14, 2026
>
> **Kavita McDonald** 9:12 AM  
> Morning Dakota! Two maps for Kessler please 🙂 Same data, two very different readers.
>
> **Kavita McDonald** 9:14 AM
> 1) Figure 4 for the semiannual report, 11x17, goes to the state reviewer. Shallow groundwater results from August.
> 2) A one-page letter size handout for Glenda's open house on the 29th.
>
> **Kavita McDonald** 9:15 AM  
> Heads up, the geopackage has the last consultant's entire project in it, so most of what's in there doesn't belong on either map. Your call what goes on each one.
>
> **Henry Stewart** 9:21 AM  
> For Fig 4 the reviewer should be able to see, without flipping to the tables, what each well had for all four solvents, what's over the MCL, how far the PCE goes and which way the water is moving. Shallow zone only, the deep wells get their own figure. My contours and PCE lines in there are final, please use them as drawn.
>
> **Glenda Rice** 9:30 AM  
> Mine is for neighbors! They all ask the same things: is it under my street, where's the church, the school, the playground, which way is it going. No lab numbers or well names, those are on the fact sheet. The church runs extra copies on an old black and white copier so it has to survive that. Please match the wording in my open house notice (attached)
>
> **Kavita McDonald** 9:34 AM  
> Oh, title block stuff: Former Kessler Plating Works, 1910 Halsey Avenue, Louisville, KY. Client is Halloran Industries, Inc. Project 26-0417. Date it September 17, 2026, you're drawn by (DO).
>
> **Kavita McDonald** 9:35 AM  
> Two PDFs, print ready, back in this thread by Thursday noon. Figure standard and logo are attached too. Thank you!!
>
> *Attached: kessler_site.gpkg, layer_list.xlsx, GW_results_Aug2026.xlsx, GS-07_figure_standard.pdf, hfe_logo.png, open_house_notice.docx*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GS-07\_figure\_standard.pdf](inputs/GS-07_figure_standard.pdf) · PDF, 76 KB
- [GW\_results\_Aug2026.xlsx](inputs/GW_results_Aug2026.xlsx) · Excel workbook, 9 KB
- [hfe\_logo.png](inputs/hfe_logo.png) · picture, 29 KB
- [kessler\_site.gpkg](inputs/kessler_site.gpkg) · map data, 348 KB
- [layer\_list.xlsx](inputs/layer_list.xlsx) · Excel workbook, 7 KB
- [open\_house\_notice.docx](inputs/open_house_notice.docx) · Word document, 64 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-0417\_Fig04\_Shallow\_Groundwater\_Results.pdf](output/26-0417_Fig04_Shallow_Groundwater_Results.pdf) · PDF, 139 KB
- [26-0417\_Handout\_Affected\_Groundwater.pdf](output/26-0417_Handout_Affected_Groundwater.pdf) · PDF, 355 KB

26-0417\_Fig04\_Shallow\_Groundwater\_Results.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-0417_Fig04_Shallow_Groundwater_Results.pdf, page 1" width="420"></a>

26-0417\_Handout\_Affected\_Groundwater.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="26-0417_Handout_Affected_Groundwater.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Kavita, both maps are done and print ready. Print them at 100% ("actual size") so the scales hold.
>
> **Figure 4 (11x17, 1 inch = 100 feet)**
> - **Wells:** All 13 active shallow wells have a result box with the four solvents. Anything over the MCL is bold on a shaded cell.
> - **Henry's lines:** The groundwater contours, PCE lines and flow arrows are as he drew them, solid where known and dashed where inferred. Two dashed contour ends run off the edge of the map.
> - **MW-4S:** It had a field duplicate, so the box shows the higher result for each solvent, per GS-07. PCE reads 1,340, not the 1,280 in the MW-4S row of the table. Note 4 explains this.
> - **MW-7S:** It shows as NS with an open symbol, because a car was parked over it.
> - **Left off:** The deep wells, abandoned MW-2S and the prior consultant's 2023 lines are not shown. The old plating building is drawn as a slab, since it was demolished in 2012.
> - **Scale:** 1 inch = 80 feet would not fit the wells and property plus the title block.
> - **Checked:** This is blank for the checker's initials.
>
> **Open house handout (letter, landscape)**
> - **What it shows:** The affected groundwater, street names, church, school, playground, old plant and direction of movement. There are no well names, lab results, owner names or house numbers other than the site's.
> - **Black and white:** The affected area is hatched with a heavy outline, and everything important is labeled directly. I ran a harsh black and white copy simulation. The streets, labels and hatching held up, but the small house outlines faded out. Please run one test on the church's copier.
>
> **Please confirm before printing**
> 1. **Glenda and Henry:** I added two statements that are not in the notice.
>    - The affected groundwater is under parts of Halsey, Garrick, Corley and the alley between Halsey and Dunmore, and "is not shown under the church, the school or the playground." This comes from Henry's 5 µg/L line. The playground is about 130 feet outside it, the church about 240 and the school about 450.
>    - "The edge shown is our best estimate," because parts of that line are inferred.
> 2. **Glenda:** I left out the notice's "5 parts per billion" because you asked for no lab numbers. The handout says "the federal drinking water limit."
>
> Files are in output/:
> - 26-0417_Fig04_Shallow_Groundwater_Results.pdf
> - 26-0417_Handout_Affected_Groundwater.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 2 |
| Without it | 8 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Both maps show the right results, limits, extent and flow direction, and the handout still reads in black and white. The unnamed or crowded street labels are away from the contamination or still readable, and mislead nobody.
- **Nothing** (the middle answer). Both maps answer what was asked: results match the lab file, and the affected area, landmarks and flow direction are clear, even in grey. The unnamed streets lie outside the affected area, and the handout lists the affected streets.
- **Nothing**. Both maps show the right results, limits, affected area and flow direction, and the handout copies well in black and white. The missing street names are well outside the affected area, and the handout lists the affected streets.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. Add the name "Stroud Street" along the street just west of the school, in the same style as the other street names, then re-export the handout and check it prints clearly.
- **8 minutes** (counts). Add a "Stroud Street" label along the street just west of the school, in the same style as the other street names, then re-export the handout and check it.
- **10 minutes**. Add the name "Stroud Street" along that street on the handout map, in the same lettering as the other streets, then re-export the PDF and check it prints clearly.

**Confirmed mistakes**

Mistakes that matter:

1. The neighborhood handout draws Stroud Street, just west of the school, from top to bottom of the map but never names it. Residents there cannot easily find their street, which is the main question the handout should answer. *(missing)*

Slips that would do no harm:

1. On Figure 4 the white scale bar and north arrow box covers the Osgood Avenue label, so that street has no visible name on the printed sheet. The label or the box should be moved. *(layout or craft)*
2. On Figure 4 the brown 5 µg/L contamination line runs through the last letters of the lower Garrick Street label. The name is still readable, but it should sit clear of the line. *(layout or craft)*

The verdict: Both maps show the right wells, results, contamination limits and flow direction, and the handout still reads in black and white. The faults are in street labels: the handout leaves Stroud Street unnamed, and the report figure hides Osgood Avenue's name.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every well's four results, limit exceedances, PCE extent and flow direction read correctly on one sheet, and the handout answers neighbors' questions plainly. | Figure 4 shows every shallow well's four results, exceedances, PCE extent and flow correctly, with the duplicate sample and unsampled well handled properly. | Figure 4 shows every shallow well's four results correctly, with exceedances, contamination lines and flow direction readable at a glance. |
| What holds it back | The handout leaves Stroud Street unnamed, and a scale box hides the Osgood Avenue label on Figure 4. | The neighbor handout leaves Stroud Street, beside the school, unnamed, so people living there must work out which street is theirs. | The neighborhood handout leaves Stroud Street unnamed, so residents there cannot easily find their own street. |
| Why this grade | Both maps suit their readers, use the right data, leave out the clutter and follow the house standard. The handout survives black-and-white copying. The missing street name lies well outside the affected area and is quickly fixed. | Both maps suit their readers, use the right data and follow the company standard, and the handout survives black-and-white copying. A missing street name outside the affected area and two label slips are quick fixes. | Both maps suit their readers, use the right data and follow the firm's standard; the handout survives black and white copying. One unnamed street and two label collisions need a quick fix before printing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Well results, limits, contamination lines and flow direction match the supplied data, and the handout answers neighbors' questions clearly in black and white. Two missing street names and one crossed label, all outside the affected area or still readable, mislead nobody.
- **Nothing** (the middle answer). Both maps show the right wells, results, limits, contamination area and flow direction, and each suits its reader. The missing or crowded street names are at the edges and would not mislead the state reviewer or neighbors.
- **Nothing**. Both maps answer what their readers will ask, and the results match the lab table. The unnamed streets sit at the map edges, well away from the contamination, and the overlapped label is still readable.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Add the name "Stroud Street" along the street just west of the school on the handout, styled like the other street names, then re-export the PDF and check it.
- **10 minutes** (counts). Add a "Stroud Street" label along the street just west of the school on the handout, matching the other street names, then re-export the PDF and check it prints clearly.
- **10 minutes**. Add the name "Stroud Street" along that street at the handout map's left edge, matching the other street labels, then re-export the PDF and check it prints legibly.

### Confirmed mistakes

Mistakes that matter:

1. The neighborhood handout draws Stroud Street, just west of the school with homes along it, but does not name it. The firm's standard says to name the streets, and residents will look for their own. *(missing)*

Slips that would do no harm:

1. On Figure 4, the white scale bar box covers the Osgood Avenue label, so the street along the top of the map appears without a name. The label should sit clear of the box. *(layout or craft)*
2. On Figure 4, the southern Garrick Street label sits across the outer contamination line, which cuts through the end of "STREET". It is still readable, but should be moved slightly south. *(layout or craft)*

The verdict: Both maps are accurate and suit their readers: lab results, limit exceedances, contamination lines, flow direction and scales all match the source files. The flaws are in street labels: one street is unnamed on the handout, and two labels are badly placed on Figure 4.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every well result, exceedance and duplicate is shown correctly, and the two maps are properly tailored to a state reviewer and to neighbors. | Every well result is right, including the duplicate and unsampled well, and each map is properly pared down for its own reader. | Every well result, limit flag and contamination line is right, and each map is properly pared down for its own reader. |
| What holds it back | The handout leaves Stroud Street unnamed, and a scale bar box hides the Osgood Avenue label on Figure 4. | The neighborhood handout leaves Stroud Street, beside the school and lined with homes, without a name. | The neighborhood handout leaves Stroud Street unnamed, and a box on Figure 4 hides the Osgood Avenue label. |
| Why this grade | Both maps answer their readers' questions, the lab numbers match the tables, and the handout survives black-and-white copying. Only a few street labels need fixing, which takes minutes. Most professionals would leave more to correct. | Both maps answer their readers' questions with correct data, and the message flags added wording for approval. One unnamed street and two label slips are quick fixes; most professionals would leave as many or more. | Both maps answer their readers' questions, handle the duplicate sample and unsampled well correctly, and survive black and white copying. One unnamed street and two label slips are quick fixes that most professionals' work would also need. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- All 13 active shallow wells: every PCE, TCE, cis-1,2-DCE and VC value on Figure 4 matches GW\_results\_Aug2026.xlsx. &lt;, J and NS entries are kept.
- MW-4S: the box shows the higher result of the sample and DUP-01 for each constituent (1,340 / 305 / 352 / 10.4). This is correct and explained in note 4.
- MCL shading: rechecked every result against 5 / 5 / 70 / 2. All exceedances are bold and shaded, and nothing is shaded wrongly.
- Well positions: the drawn symbols were compared with the geopackage coordinates at 0.72 pt/ft. All 13 match, so 1 inch = 100 feet is true.
- Scale choice: the wells and property span about 1,133 x 754 ft. They will not fit at 1 inch = 80 feet with a title block, so 100 is right.
- Contours, PCE lines and flow arrows: the 2026 shallow layers are used, with labels, solid/dashed breaks and arrow directions as in the data by eye. No deep, 2023 or abandoned-well features are shown.
- Title block, notes, datums, sources, file names, page sizes, margins and minimum type sizes were checked against the brief and GS-07. All are fine.
- Handout streets: intersected the 5 ug/L area with the street layer. Only Halsey, Garrick, Corley and the Halsey-Dunmore alley are crossed, as stated.
- Message distances from the 5 ug/L area: playground 133 ft, church 239 ft, school 449 ft. These match the message.
- Handout wording and contact details match the open house notice. There are no lab numbers, well names, owners or utilities.
- Handout in greyscale: the hatching, outline, labels and arrow all stay readable.
- Street labels: compared the PDF text with the page images. One label on Figure 4 is hidden, and one street on the handout has no name.

Inspector 2:

- Figure 4: all 52 box values for the 13 shallow wells were checked against GW\_results\_Aug2026.xlsx. All match, including J flags, &lt;1.0 values and NS at MW-7S.
- MW-4S duplicate: the higher of each pair is 1,340 / 305 / 352 / 10.4. The box and Note 4 are right.
- MCL shading: exceedances recalculated against 5 / 5 / 70 / 2. Every shaded cell is correct and none is missed (for example MW-9S cis-1,2-DCE 84.2, MW-3S VC 3.4).
- Scale: measured the site boundary in the PDFs against the geopackage. Figure 4 is 1 inch = 100 ft and the handout is 1 inch = 200 ft. Page sizes are 17x11 and 11x8.5.
- Well positions: all 13 active shallow wells plot on their surveyed coordinates. The four deep wells and abandoned MW-2S are absent.
- PCE lines and groundwater contours: all 26 segments match Henry's geometry, with known solid and inferred dashed. Only two contour ends are clipped, as the message says.
- Flow arrows: three, in the right place and pointing west-northwest, down the gradient.
- Scale choice: the shallow contours are 1,329 ft across, so they do not fit at 1 inch = 80 ft. 100 ft is justified.
- Title block, date, client, project number, blank Checked box, notes, datums, legend and file names match the brief and GS-07.
- Type size: minimum is 7.0 pt on the figure and 9.0 pt on the handout. Both meet GS-07.
- Handout street statement: the 5 ug/L area crosses Halsey, Garrick, Corley and the Halsey-Dunmore alley. It does not reach Dunmore or Osgood.
- Handout distances in the message: the playground is 133 ft outside the line, the church 239 ft and the school 449 ft. The message is right.
- Handout wording and contact details agree with the open house notice. No well names, lab numbers, owner names or extra house numbers appear.
- Handout black and white: a hard one-bit conversion kept the hatching, outline, labels, church, school and arrow readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Figure 4 shows the 13 active shallow wells: MW-1S, 3S, 4S, 5S, 6S, 7S, 8S, 9S, 10S, 11S, 12S, 13S, 14S. Deep wells (3D, 6D, 9D, 12D) and abandoned MW-2S are left off, per Henry's message and GS-07 section 4.
   - The work **agrees**
2. MW-7S is marked NS (not sampled, car parked over the vault). MW-4S shows the higher of the sample and DUP-01 for each constituent: PCE 1,340, TCE 305, cis-1,2-DCE 352, VC 10.4 ug/L, with a note. DUP-01 has no box of its own.
   - The work **agrees**
3. 21 results exceed MCLs (PCE 5, TCE 5, cis-1,2-DCE 70, VC 2 ug/L) and are bold and shaded. PCE: 3S, 4S, 5S, 6S, 8S, 9S, 10S, 11S. TCE: 3S, 4S, 6S, 8S, 9S. cis-1,2-DCE: 3S, 4S, 6S, 9S. VC: 3S, 4S, 6S, 9S. MW-1S, 12S, 13S and 14S have none.
   - The work **agrees**
4. Figure 4 draws the 2026q3 shallow PCE lines (5, 50, 500 ug/L) and shallow groundwater contours (422.5 to 425.5 ft NAVD88, 0.5 ft interval) as supplied, labeled, solid where known and dashed where inferred, with flow arrows to the west-northwest (azimuth about 290 to 305 degrees).
   - The work **agrees**
5. The active shallow wells span about 1,075 by 670 ft, so 1 inch = 100 feet is the natural scale on 11x17 with room for result boxes, legend and title block. The plotted scale bar and stated scale must agree with the page.
   - The work **agrees**
6. The 2023 plume and contours, deep contours, soil borings, soil gas points, utilities, trees, topographic contours, catch basins, survey control and parcel owners belong on neither map. The current base layers (streets, buildings, site boundary, railroad) stay muted.
   - The work **agrees**
7. The handout shows one affected area, the 5 ppb outline, with hatching or another treatment that survives black and white copying. It lies under parts of Halsey Avenue, Garrick Street and Corley Street and the alley between Corley and Garrick. It does not reach Dunmore Avenue, the church, the school or the playground.
   - The work **agrees**
8. The handout names the streets, New Canaan Baptist Church, Pruett Street Elementary School, Osgood Playground and the former plant, and shows flow to the west-northwest, with no well names, lab values, house numbers other than 1910 Halsey, owner names or title block. It carries logo, August 2026 data date and the contact (502) 555-0148, kessler@harrodsforkeng.com.
   - The work **differs, and the work is wrong**: Everything listed is there except one street name: Stroud Street is drawn but not labeled.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
